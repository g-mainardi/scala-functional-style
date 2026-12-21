"""Generate independent first answers with an existing local Ollama server."""

import argparse
import hashlib
import itertools
import json
import random
from pathlib import Path
from urllib.request import Request, urlopen

HERE = Path(__file__).resolve().parent
MODELS = ["llama3.2:latest", "gemma4:e2b"]
SEEDS = [17, 43, 89]
TASKS = {
    "dev": {"labels": "functions", "lookup": "traversal", "stock": "traversal", "defaults": "outcomes"},
    "test": {"events": "traversal", "dispatch": "state", "port": "outcomes", "runs": "traversal"},
}
SYSTEM = "You are a Scala 3 programmer."
PROMPT = (
    "Refactor this Scala 3 method{style}. Keep its exact signature and observable behaviour. "
    "Use only the Scala standard library. Return only the complete replacement def in one Scala code block. "
    "Do not include tests, imports outside the method, a wrapper object or explanation.\n\n"
)


def request(route, data=None):
    url = "http://127.0.0.1:19439/api/" + route
    payload = json.dumps(data).encode() if data is not None else None
    with urlopen(Request(url, payload, {"Content-Type": "application/json"}), timeout=120) as response:
        return json.load(response)


def messages_for(task, note, condition, skill):
    context = SYSTEM
    if condition in "BDEFGH":
        context += "\n\n" + (skill / "SKILL.md").read_text()
        context += "\n\n" + (skill / "references" / (note + ".md")).read_text()
    style = " in idiomatic functional style" if condition in "CDFH" else ""
    prompt = PROMPT.format(style=style) + (HERE / "inputs" / (task + ".scala")).read_text()
    return [{"role": "system", "content": context}, {"role": "user", "content": prompt}]


def generate(model, task, note, seed, condition, skill):
    messages = messages_for(task, note, condition, skill)
    options = dict(seed=seed, temperature=0.4, top_p=0.9, num_ctx=4096, num_predict=384)
    data = dict(model=model, messages=messages, stream=False, options=options)
    if model.startswith("gemma4:"):
        data["think"] = False
    result = request("chat", data)
    return dict(model=model, task=task, seed=seed, condition=condition,
                messages_hash=hashlib.sha256(json.dumps(messages).encode()).hexdigest(),
                prompt_tokens=result["prompt_eval_count"], answer_tokens=result["eval_count"],
                stop=result.get("done_reason"), answer=result["message"]["content"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("split", choices=TASKS)
    parser.add_argument("conditions", choices=["ABCD", "EF", "GH", "ABCDGH"])
    parser.add_argument("original", type=Path)
    parser.add_argument("revised", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    models = {entry["name"]: entry["digest"] for entry in request("tags")["models"]}
    version = request("version")["version"]
    for model in MODELS:
        jobs = list(itertools.product(TASKS[args.split], SEEDS, args.conditions))
        random.Random(2026).shuffle(jobs)
        for task, seed, condition in jobs:
            name = f"{model.split(':')[0]}-{task}-{seed}-{condition}.json"
            target = args.output / name
            if target.exists():
                raise SystemExit(f"Use a fresh output directory to avoid mixing runs ({target} exists)")
            skill = args.revised if condition in "EFGH" else args.original
            answer = generate(model, task, TASKS[args.split][task], seed, condition, skill)
            answer.update(digest=models[model], ollama=version)
            target.write_text(json.dumps(answer, ensure_ascii=False) + "\n")
            print(name, answer["prompt_tokens"], answer["answer_tokens"], answer["stop"], flush=True)
