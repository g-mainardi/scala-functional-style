"""Score reviewed answers locally. This compiles and executes Scala code."""

import argparse
import csv
import json
import re
import shutil
import subprocess
import tempfile
import textwrap
from pathlib import Path

HERE = Path(__file__).resolve().parent
MARKERS = re.compile(r"\b(?:var|while|return|mutable)\b")


def method(answer):
    blocks = re.findall(r"```(?:scala3?)?\s*\n(.*?)```", answer, re.I | re.S)
    return textwrap.dedent(blocks[0] if blocks else answer).strip()


def wrap(name, task, source):
    tests = (HERE / "checks" / f"{task}.scala").read_text()
    return (f"object {name} {{\n" + textwrap.indent(source, "  ") +
            "\n  def main(args: Array[String]): Unit = {\n" +
            textwrap.indent(tests, "    ") + '\n    println("CHECKS_OK")\n  }\n}\n')


def run(directory, files, version):
    # Compile independent objects together. Drop diagnosed files and retry the others.
    outcomes = {}
    pending = dict(files)
    while pending:
        with tempfile.TemporaryDirectory(dir=directory) as work:
            for name, program in pending.items():
                (Path(work) / f"{name}.scala").write_text(program)
            command = [shutil.which("scala-cli") or "scala", "compile", ".", "--print-class-path",
                       "--server=false", "--scala", version, "--jvm", "system", "-color:never"]
            result = subprocess.run(command, cwd=work, capture_output=True, text=True, timeout=180)
            if result.returncode:
                failed = set(re.findall(r"^-- .*Error: .*/(Trial\d+)\.scala:", result.stderr + result.stdout, re.M))
                if not failed and "java.lang.AssertionError" in result.stderr:
                    # An invalid expression can also crash the compiler before diagnostics.
                    if len(pending) == 1:
                        outcomes[next(iter(pending))] = "compiler-crash"
                    else:
                        items = list(pending.items())
                        middle = len(items) // 2
                        for group in (items[:middle], items[middle:]):
                            outcomes.update(run(directory, dict(group), version))
                    break
                if not failed or not failed.issubset(pending):
                    raise RuntimeError(result.stderr[:2000])
                for name in failed:
                    outcomes[name] = "compile"
                    pending.pop(name)
                continue
            classpath = result.stdout.strip().splitlines()[-1]
            for name in pending:
                try:
                    candidate = subprocess.run(
                        ["java", "-XX:-UsePerfData", "-Xmx192m", "-cp", classpath, name], cwd=work,
                        capture_output=True, text=True, timeout=5,
                    )
                    if candidate.returncode == 0 and candidate.stdout.strip() == "CHECKS_OK":
                        outcomes[name] = "pass"
                    elif candidate.returncode == 1 and 'Exception in thread "main"' in candidate.stderr:
                        outcomes[name] = "behaviour"
                    else:
                        raise RuntimeError(f"Unexpected JVM result for {name}: {candidate!r}")
                except subprocess.TimeoutExpired:
                    outcomes[name] = "timeout"
            break
    return outcomes


def evaluate(records, version):
    names, files, answers = {}, {}, []
    for row in records:
        source = method(row["answer"])
        task = row["task"]
        original = (HERE / "inputs" / f"{task}.scala").read_text()
        signature = original.split(" = {")[0]
        if re.sub(r"\s", "", source).startswith(re.sub(r"\s", "", signature) + "="):
            name = names.setdefault((task, source), f"Trial{len(names)}")
            files[name] = wrap(name, task, source)
        else:
            name = None
        markers = MARKERS.findall(re.sub(r"//[^\n]*|/\*.*?\*/", "", source, flags=re.S))
        answers.append((row, name, markers))
    with tempfile.TemporaryDirectory() as work:
        outcomes = run(work, files, version)
    for row, name, markers in answers:
        yield [row[k] for k in ("model", "task", "seed", "condition")] + [
            version, outcomes.get(name, "format"), " ".join(sorted(set(markers))),
        ]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="reviewed JSON directory, JSONL file, or the inputs directory for a self-test")
    parser.add_argument("output", type=Path)
    parser.add_argument("--version", default="3.10.0")
    args = parser.parse_args()
    self_test = args.input.resolve() == HERE / "inputs"
    if self_test:
        records = [dict(model="original", task=p.stem, seed=0, condition="-", answer=p.read_text())
                   for p in sorted(args.input.glob("*.scala"))]
        if {row["task"] for row in records} != {p.stem for p in (HERE / "checks").glob("*.scala")}:
            raise SystemExit("Each original must have a matching check file")
    elif args.input.is_dir():
        records = [json.loads(p.read_text()) for p in sorted(args.input.glob("*.json"))]
    else:
        records = [json.loads(line) for line in args.input.read_text().splitlines()]
    if not records:
        raise SystemExit("No answers found")
    results = list(evaluate(records, args.version))
    with args.output.open("w") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(["model", "task", "seed", "condition", "scala", "status", "markers"])
        writer.writerows(results)
    print(f"{len(results)} records checked on Scala {args.version}")
    if self_test and any(row[5] != "pass" for row in results):
        raise SystemExit(f"An original failed its checks. See {args.output}")
