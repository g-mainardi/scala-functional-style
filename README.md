# Functional Scala 3 for coding agents

[![CI](https://github.com/g-mainardi/scala-functional-style/actions/workflows/ci.yml/badge.svg)](https://github.com/g-mainardi/scala-functional-style/actions/workflows/ci.yml) [Latest release](https://github.com/g-mainardi/scala-functional-style/releases/latest) · [MIT](LICENSE)

[This skill](skills/scala-functional-style/SKILL.md) helps coding agents write and review Scala 3 while preserving observable behaviour. For example, a queue may accept only the initial ready items. Partitioning the entire queue would also accept later items beyond a blocked entry.

## Install

From your project directory, use the [skills CLI](https://github.com/vercel-labs/skills) to select your agent and install the tagged release.

```sh
npx skills add g-mainardi/scala-functional-style@v1.1.0 --skill scala-functional-style
```

For Codex and Claude Code together, add `-a codex -a claude-code`. Add `-g` for a user-level installation. The installed skill is Markdown and works offline. Scala, Python and a university account are only relevant for running checks or reading the original references.

| Environment | Manual installation |
| --- | --- |
| Codex or a client that reads `.agents/skills/` | Extract the [skill ZIP](https://github.com/g-mainardi/scala-functional-style/releases/latest/download/scala-functional-style.zip) into `.agents/skills/` in your project. |
| Claude Code | Extract the ZIP into `.claude/skills/`. If you already installed it for Codex, you can link `.claude/skills/scala-functional-style` to `../../.agents/skills/scala-functional-style`. |
| Another [Agent Skills](https://agentskills.io/specification) client | Put the extracted `scala-functional-style/` folder in the skill directory supported by that client. |
| An agent without skill discovery | Attach the [single Markdown guide](https://github.com/g-mainardi/scala-functional-style/releases/latest/download/scala-functional-style.md) or include it in the agent's project context. Ask it to apply the guide explicitly. |

The ZIP contains one folder with `SKILL.md`, five practical notes, a separate source index and the license. Check that the entry point is one level below the client's skills directory. The [checksums](https://github.com/g-mainardi/scala-functional-style/releases/latest/download/SHA256SUMS) cover both downloads.

## Try it

> Use scala-functional-style to review this Scala 3 function. Explain which inputs would change behaviour if we replaced the loop with a fold, then propose the smallest safe refactoring.

Give the agent the function or point it to your source file. Keep build commands, Scala versions and API constraints in the project's own instructions.

## How we developed the skill

We reviewed the [PPS course](https://virtuale.unibo.it/course/view.php?id=71104) units 02–07, the [Scala lecture repository](https://github.com/mviroli/mviroli-public-pps25-code-scala/tree/d8c55bdcd73f25d34d3f9b653706e54e5b7e893a) and lab material. The lecture repository targets Scala 3.3.5. We also check Scala 3.10.0 because the first consuming project uses it.

For each topic we compared a worked lecture example with a decision an agent faces in application code. We treated exercises with missing implementations as specifications and used tests to identify distinguishing inputs. For example, lab 06 distinguishes splitting at the first failure from classifying every element. Lab 04 asks for a custom Try, while application code can use the standard library. The [state note](skills/scala-functional-style/references/state.md) records a case where moving a read within a comprehension changes the sequence of effects.

| Decision | Material | Worked examples |
| --- | --- | --- |
| Which combinations should a type permit? | 02–04, 07 | [Enums, companion extensions and checked opaque types](skills/scala-functional-style/references/domain.md) |
| What changes between callers? | 02, 04 | [Composition, partial application, ordering and contextual selection](skills/scala-functional-style/references/functions.md) |
| How far must the algorithm traverse? | 02, 03, 06 | [Prefixes, folds, lazy searches and a stack-safe tree search](skills/scala-functional-style/references/traversal.md) |
| What information must a failure retain? | 04, 06 | [Lazy fallback, typed errors and exception boundaries](skills/scala-functional-style/references/outcomes.md) |
| Who owns state and when do effects run? | 04, 05, 07 | [Transitions, snapshots and deferred input](skills/scala-functional-style/references/state.md) |

The [PPS index](skills/scala-functional-style/references/sources.md) groups slide numbers and pinned source links by decision so agents can load examples separately. Some links require a university login. All worked snippets here are original. The course downloads and session credentials stay outside the repository.

## Verification

Run the following commands from this directory with Python 3, JDK 21 and Scala CLI on PATH as `scala-cli` or `scala`. The first run may download Scala dependencies.

```sh
python3 check.py
python3 check.py evaluation/results/baseline/Batch.scala
python3 check.py evaluation/results/guided/Batch.scala
```

The first command checks relative links and runs the Scala blocks in separate local scopes. The next two run the same behavioural checks on each saved answer. Use reviewed candidate files only, since these commands execute them. The [initial comparison](evaluation/README.md) records two independent Codex sessions. The [larger comparison](evaluation/factorial/README.md) covers eight methods, two local models, three seeds and two prompt styles.

Across four held-out methods, the models using the revised guide passed 20 of 24 trials with a generic prompt and 12 of 24 when the prompt also requested functional style. The unaided models passed 18 and 15 respectively. These small trials show mixed results. Keep checking behaviour against the project tests.

When adding a technique, include a case where another plausible choice would behave differently. Record slide numbers and commit links under the corresponding decision in the source index. Run both compilers and check for a version difference before generalising a rule.

## Distribution

CI runs on pull requests and pushes to main. It checks the ZIP against the skill directory, installs the skill for Codex and Claude Code in a disposable project and runs the examples, both initial refactorings and the eight original methods on both Scala versions. CI checks the archived comparison tables offline. It never invokes a model or runs the generated answers from the larger comparison.

Run `python3 package.py` from the repository root to build the ZIP, single Markdown guide and SHA-256 checksums in `dist/`. The guide includes every note in the order listed by the skill. Release assets are built from the tagged revision.

The original skill, examples and supporting code use the [MIT license](LICENSE). Linked course materials remain with their respective authors and are excluded from the downloads.
