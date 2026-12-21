"""Check the shape of the archived experiment and summarise paired first answers. No model or Scala calls."""

import csv
import json
from itertools import product
from pathlib import Path
from statistics import mean

from generate import MODELS, SEEDS, TASKS
from score import method

HERE = Path(__file__).resolve().parent
VERSIONS = ("3.3.5", "3.10.0")


def index(rows, expected):
    indexed = {}
    for row in rows:
        key = row["model"], row["task"], int(row["seed"]), row["condition"]
        if key in indexed:
            raise ValueError(f"Duplicate row {key}")
        indexed[key] = row
    if set(indexed) != expected:
        raise ValueError(f"Missing or unexpected keys: {set(indexed) ^ expected}")
    return indexed


def passed(row):
    return int(row["status"] == "pass")


def report(split):
    conditions = "ABCDEFGH" if split == "dev" else "ABCDGH"
    tasks = TASKS[split]
    units = list(product(MODELS, tasks, SEEDS))
    keys = set(product(MODELS, tasks, SEEDS, conditions))
    records = (HERE / f"{split}.jsonl").read_text().splitlines()
    answers = index(map(json.loads, records), keys)
    unique = {(row["task"], method(row["answer"])) for row in answers.values()}
    print(f"{split}   {len(answers)} answers   {len(unique)} distinct methods after extraction")
    scores = []
    for version in VERSIONS:
        with (HERE / f"{split}-{version}.csv").open() as source:
            data = index(csv.DictReader(source), keys)
        if any(row["scala"] != version for row in data.values()):
            raise ValueError("Wrong compiler version")
        allowed = {"pass", "compile", "compiler-crash", "behaviour", "format", "timeout"}
        if any(row["status"] not in allowed for row in data.values()):
            raise ValueError("Unknown result")
        scores.append(data)
        print(version, "pass", "pass_without_markers", "mean_prompt_tokens", *tasks, *MODELS)
        for condition in conditions:
            rows = [data[u + (condition,)] for u in units]
            tokens = mean(answers[u + (condition,)]["prompt_tokens"] for u in units)
            print(condition, sum(map(passed, rows)),
                  sum(passed(r) and not r["markers"] for r in rows), round(tokens, 1),
                  *(sum(passed(r) for r in rows if r["task"] == task) for task in tasks),
                  *(sum(passed(r) for r in rows if r["model"] == m) for m in MODELS))
        for before, after in ("AG", "CH", "BG", "DH"):
            delta = [passed(data[u + (after,)]) - passed(data[u + (before,)]) for u in units]
            print(f"{before} -> {after}   gained {delta.count(1)}   lost {delta.count(-1)}   tied {delta.count(0)}")
    changed = [key for key in sorted(keys) if passed(scores[0][key]) != passed(scores[1][key])]
    print("Different pass/fail between compilers", changed)


if __name__ == "__main__":
    for split in TASKS:
        report(split)
