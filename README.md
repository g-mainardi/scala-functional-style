# Functional Scala 3 for coding agents

[The skill](skills/scala-functional-style/SKILL.md) helps an agent choose a Scala 3 implementation from the behaviour the caller needs. For example, a queue may accept only the initial ready items. Partitioning the entire queue would also accept later items beyond a blocked entry.

## Use in a project

Copy `skills/scala-functional-style` into `.agents/skills/` and link `.claude/skills/scala-functional-style` to `../../.agents/skills/scala-functional-style` for Claude Code. The six Markdown files work offline. Keep the project's build commands, Scala version and API constraints in its own instructions. Record the source revision alongside a vendored copy and compare the two trees when updating it.

## How we developed the skill

We reviewed the [PPS course](https://virtuale.unibo.it/course/view.php?id=71104) units 02–07, the [Scala lecture repository](https://github.com/mviroli/mviroli-public-pps25-code-scala/tree/d8c55bdcd73f25d34d3f9b653706e54e5b7e893a) and lab material. The lecture repository targets Scala 3.3.5. We also check Scala 3.10.0 because the first consuming project uses it.

For each topic we compared a worked lecture example with a decision an agent faces in application code. We treated exercises with missing implementations as specifications and used tests to identify distinguishing inputs. For example, lab 06 distinguishes splitting at the first failure from classifying every element. Lab 04 asks for a custom Try, while application code can use the standard library. The [state note](skills/scala-functional-style/references/state.md) records a case where moving a read within a comprehension changes the sequence of effects.

| Decision | Material | Worked examples |
| --- | --- | --- |
| Which combinations should a type permit? | 02–04, 07 | [Enums, companion extensions and checked opaque types](skills/scala-functional-style/references/domain.md) |
| What changes between callers? | 02, 04 | [Composition, partial application, ordering and contextual selection](skills/scala-functional-style/references/functions.md) |
| How far must the algorithm traverse? | 02, 03, 06 | [Prefixes, folds and a stack-safe tree search](skills/scala-functional-style/references/traversal.md) |
| What information must a failure retain? | 04, 06 | [Lazy fallback, typed errors and exception boundaries](skills/scala-functional-style/references/outcomes.md) |
| Who owns state and when do effects run? | 04, 05, 07 | [Transitions, snapshots and deferred input](skills/scala-functional-style/references/state.md) |

References identify the slide numbers and pin links to the source revisions. Some links require a university login. All worked snippets here are original. The course downloads and session credentials stay outside the repository.

## Verification

Run the following commands from this directory with Python 3, JDK 21 and the Scala CLI distribution of `scala` on PATH. The first run may download Scala dependencies.

```sh
python3 check.py
python3 check.py evaluation/results/baseline/Batch.scala
python3 check.py evaluation/results/guided/Batch.scala
```

The first command checks relative links and runs the Scala blocks in separate local scopes. The next two run the same behavioural checks on each saved answer. Use reviewed candidate files only, since these commands execute them. The [comparison report](evaluation/README.md) records the prompt, conditions, observations and limits.

When adding a technique, include a case where another plausible choice would behave differently. Keep slide numbers and commit links next to the explanation. Run both compilers and check for a version difference before generalising a rule.
