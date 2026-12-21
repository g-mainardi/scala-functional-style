# Does the guide change a refactoring?

We compared the first method returned by a model with and without a short instruction to use functional style. For each prompt we also varied the guidance supplied to the model. The [first Codex trial](../README.md) is a separate experiment.

## Conditions

| Guidance | Generic prompt | Explicitly functional prompt |
| --- | --- | --- |
| No skill | A | C |
| [v1.0.0](https://github.com/g-mainardi/scala-functional-style/tree/d7162989ae9a10c5a8c5a906ba286ef247f5826d/skills/scala-functional-style) | B | D |
| [First revision](https://github.com/g-mainardi/scala-functional-style/tree/dc49f7ab295c0a90f9689fe9b0b359ed3819f993/skills/scala-functional-style), development only | E | F |
| [Selected revision](https://github.com/g-mainardi/scala-functional-style/tree/572220f1782fd2a2603d4409a70d96fcba02fc2a/skills/scala-functional-style) | G | H |

Each cell contains 24 attempts per split, from four tasks, two models and three seeds. The unit of comparison is the same task, model and seed. [generate.py](generate.py) contains the prompts and the task-to-note mapping. The only change to the user request was adding “in idiomatic functional style”. Guided runs appended the entry point and one entire predetermined note to the system message. No run received tests, earlier answers or compiler feedback. This measures the effect of supplying content. An agent's ability to discover the skill and select the right note needs a separate experiment.

## Development

We wrote all eight [inputs](inputs/) and their [checks](checks/) before comparing the revisions. We used the first four to diagnose failures and choose the revision with the most passes on Scala 3.10.0. The remaining four received only the original and selected guidance alongside the two controls. The selected skill was committed before generating those answers.

| Task | A | B | C | D | E | F | G | H |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Cleaned labels, order and duplicates | 6 | 6 | 6 | 4 | 5 | 5 | 6 | 6 |
| First successful lookup, exact read trace | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Stock after rejected updates | 3 | 2 | 6 | 4 | 6 | 6 | 6 | 6 |
| Validated value and lazy default | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| **Passes out of 24** | **10** | **8** | **12** | **8** | **11** | **11** | **12** | **13** |

A guarded update sometimes became a reset to zero. The first revision used a longest-word example with an explicit unchanged branch. It also showed how to stop after the first successful transformation and how to validate the transformed value before calling a fallback. The second revision used a lazy iterator with `nextOption()`, added a check for accidentally flattening strings into characters, and separated the source index from the working notes. Mean prompt length across the two guided prompts fell from 1,549 tokens in v1.0.0 to 1,400 on this split. These changes were evaluated together.

Across both prompt styles the selected revision passed 25/48, compared with 16/48 for v1.0.0 and 22/48 without guidance. The development cases influenced the changes and include examples close to the notes. First-success lookup remained unsolved with guidance, and several answers still passed a function where a value was required. One passing revision retained a redundant `var`.

## Held-out results

| Task | A | B | C | D | G | H |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `events` selects labels while preserving order and duplicates | 6 | 4 | 5 | 5 | 6 | 5 |
| `dispatch` interleaves claim and send callbacks | 6 | 4 | 3 | 3 | 5 | 1 |
| `port` distinguishes absence, syntax and range | 3 | 6 | 4 | 6 | 5 | 3 |
| `runs` removes only adjacent duplicates | 3 | 0 | 3 | 0 | 4 | 3 |
| **Passes out of 24** | **18** | **14** | **15** | **14** | **20** | **12** |
| Passes without the four imperative markers | 15 | 13 | 15 | 14 | 18 | 12 |
| Llama passes out of 12 | 6 | 7 | 3 | 6 | 9 | 5 |
| Gemma passes out of 12 | 12 | 7 | 12 | 8 | 11 | 7 |

With the generic prompt, supplying the selected guide gained four passes and lost two relative to the unaided prompt. With the explicitly functional prompt, it gained two and lost five. Combining the prompts, the selected version passed 32/48, v1.0.0 passed 28/48 and the unaided models passed 33/48. Both the selected version and the unaided models produced 30 passing answers free of the four markers. These observations give no clear overall advantage over the unaided prompts.

The task and model matter. On `runs` the revision recovered seven passes over v1.0.0. On `port` it lost four, even though the outcomes note already contained a closely related quantity example. Gemma sometimes called `.get` on an integer it had already extracted. On `dispatch` a direct `foreach` worked, but several answers tried to encode the traversal in an unnecessary fold. Two passing G answers kept the mutable loop. One passing B answer on `events` used repeated list append. Absence of the four markers alone would miss this cost.

The generic prompt with the selected guide averaged 1,493 prompt tokens, compared with 1,695 for v1.0.0 and 146 unaided. This is a trade-off when context is limited. There were only 52 distinct extracted methods across 144 held-out replies and 83 across 192 development replies. Repeated seeds often produced the same code. Four held-out tasks and two small models cannot establish how larger agents will behave. We did not measure review quality, automatic skill selection or the effect of using a compiler to repair answers.

## Scoring and limits

[score.py](score.py) takes the first unlabelled or Scala code block, falling back to the full reply. It checks the signature prefix ignoring whitespace and runs the corresponding assertions in an isolated object. Identical extracted methods for a task share one compilation and test result. There are 41 assertions across eight tasks, covering such details as callback order, overflow, the first failure, duplicates, empty inputs and large lists. All eight originals passed on Scala 3.3.5 and 3.10.0 with Scala CLI 1.12.4 and JDK 21. A pass means the supplied checks succeeded. An unchanged body can pass.

Invalid signatures, compile failures, compiler crashes, failed assertions, uncaught exceptions and timeouts all count as failures. Three development rows triggered a compiler assertion on 3.10.0 after isolation. All three failed to compile on 3.3.5 as well. The report also counts passing answers without `var`, `while`, `return` or `mutable` after removing comments. This is a coarse signal. It misses redundant work, quadratic appends and readability issues.

During concurrent scoring one `dispatch` answer from Gemma (seed 17, G) initially failed on 3.10.0. It passed in isolation and in two subsequent full held-out runs on that compiler. We could not establish the cause. The archived results use sequential runs, with unexpected JVM output now stopping the scorer. The two compilers agree on pass or fail for every answer. A Gemma reply on `dispatch` (seed 89, H) hit the token limit after the first complete block. The block failed compilation and the attempt remains in the totals.

We used Ollama 0.40.25 locally with `llama3.2:latest` and `gemma4:e2b` (thinking disabled for Gemma). The JSONL records contain model digests, seeds, message hashes, token counts, stop reasons and answers. Each request started a fresh chat. Seeds were 17, 43 and 89, with temperature 0.4, top-p 0.9, a 4,096-token context and up to 384 generated tokens. Before the comparison, eight completed `qwen3-vl:2b` pilot calls exhausted the output budget without producing code. We replaced that model for the entire comparison. No pilot calls count towards the results.

## Reproduce

Run from `evaluation/factorial` with Python 3.10 or later. `python3 report.py` checks the paired rows and prints counts using only the archived files. To replay the Scala tests, first inspect the generated code. Use an isolated disposable environment without credentials or network access and with the Scala dependencies already cached. The scorer executes supplied code and provides no security boundary. CI runs only the eight original methods for this suite.

```sh
for version in 3.3.5 3.10.0; do
  python3 score.py inputs "/tmp/originals-$version.csv" --version "$version"
  for split in dev test; do
    python3 score.py "$split.jsonl" "/tmp/$split-$version.csv" --version "$version"
    diff -u "$split-$version.csv" "/tmp/$split-$version.csv"
  done
done
```

For new generations, load the two model digests listed in [dev.jsonl](dev.jsonl) and start a local server with `OLLAMA_HOST=127.0.0.1:19439 OLLAMA_NO_CLOUD=1 OLLAMA_NUM_PARALLEL=1 ollama serve`. Use a full clone of this repository and run the following in a second shell. The generator shuffles within each model and batch using seed 2026. Runtime and hardware differences can change a sampled answer even with the same seed.

```sh
work=$(mktemp -d)
for rev in d716298 dc49f7a 572220f; do
  mkdir "$work/$rev"
  git -C ../.. archive "$rev:skills/scala-functional-style" | tar -x -C "$work/$rev"
done
base="$work/d716298"
first="$work/dc49f7a"
selected="$work/572220f"
python3 generate.py dev ABCD "$base" "$selected" "$work/dev"
python3 generate.py dev EF "$base" "$first" "$work/dev"
python3 generate.py dev GH "$base" "$selected" "$work/dev"
python3 generate.py test ABCDGH "$base" "$selected" "$work/test"
```

Review the outputs before supplying either directory to `score.py`. The [development answers](dev.jsonl) and [held-out answers](test.jsonl) are stored separately. Neither answers nor evaluation scripts are included in the installed skill.
