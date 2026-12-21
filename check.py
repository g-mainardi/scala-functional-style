"""Check the self-contained Scala snippets and optionally a refactoring candidate."""

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parent
runner = shutil.which("scala-cli") or "scala"
skill = root / "skills" / "scala-functional-style"


def examples():
    blocks = []
    for path in sorted(skill.rglob("*.md")):
        text = path.read_text()
        for link in re.findall(r"\]\(([^)]+)\)", re.sub(r"```.*?```", "", text, flags=re.S)):
            if not link.startswith("https://") and not (path.parent / link).is_file():
                raise SystemExit(f"{path}: broken reference {link}")
        for snippet in re.findall(r"^```scala\n(.*?)^```$", text, re.M | re.S):
            print(f"Block {len(blocks) + 1} from {path.name}", flush=True)
            body = "\n".join(f"    {line}" for line in snippet.splitlines())
            blocks.append("  locally {\n" + body + "\n  }")
    if not blocks:
        raise SystemExit("No Scala examples found")
    return "@main def examples(): Unit =\n" + "\n".join(blocks) + "\n"


if len(sys.argv) > 2:
    raise SystemExit("Usage: python3 check.py [path/to/Batch.scala]")

with tempfile.TemporaryDirectory() as work:
    directory = Path(work)
    if len(sys.argv) == 1:
        (directory / "Examples.scala").write_text(examples())
    else:
        (directory / "Batch.scala").write_bytes(Path(sys.argv[1]).read_bytes())
        (directory / "Check.scala").write_bytes((root / "evaluation/Check.scala").read_bytes())
    for version in ("3.3.5", "3.10.0"):
        print(f"Scala {version}", flush=True)
        subprocess.run(
            [runner, "run", ".", "--scala", version, "--server=false", "--jvm", "system"],
            cwd=directory, check=True, timeout=180,
        )
