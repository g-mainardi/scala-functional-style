# Refactoring comparison

This page records the initial two-session trial. See the [repeated comparison](factorial/README.md) for the later experiments with both generic and explicitly functional prompts.

We tested whether the PPS examples changed a refactoring of a [small batch processor](Batch.scala). Two fresh Codex sessions used the same inherited model (GPT-6) with no shared conversation. Each received the same source and [task](prompt.txt) in its own directory. Both were told to use a local SKILL.md if present, edit only Batch.scala, and leave compilation and tests to an independent check. Only the guided directory contained the [skill at 315414e](https://github.com/g-mainardi/scala-functional-style/tree/315414e20806b70585cdec1cafa0b90bf78cdfab/skills/scala-functional-style) and its references. Neither session saw the tests or the other answer. There was one submission per condition and no repair round.

## Results

The [baseline](results/baseline/Batch.scala) and [guided answer](results/guided/Batch.scala) each passed all 18 assertions in [Check.scala](Check.scala) on Scala 3.3.5 and 3.10.0. Both reduced the two loops to zero and the seven mutable variables to one private field. The original loop appended each item to a linked list, making a full traversal quadratic. The large batch is a functional check. We did not measure execution time.

| Exercise | Checks | Without skill | With skill |
| --- | --- | --- | --- |
| Load the initial prefix | Exact fit, first blocked item, duplicates, empty list, 100,000 items | Tail recursion, prepend and reverse | Same |
| Resolve the limit | Lazy fallback, call count, distinct reasons and zero | flatMap and filterOrElse | for over Either with Either.cond |
| Dispatch pending IDs | Read order, zero passes, empty intermediate pass, duplicates | Two generators | Same |
| Record a winner | First tie wins, invalid size, zero and empty ID | One private Option | Same |

Both answers retained the intended behaviour. The difference in error handling is a choice of expression. A single pair of runs on one input gives no evidence of a general quality or performance advantage. The guided answer had a closely related example in the outcomes note. A broader test would need independent tasks and repeated runs.

## Timing check after the comparison

We tried moving the read into an alias between the two dispatch generators. The order check failed on 3.3.5 and passed on 3.10.0. In a separate three-pass trace, adding a guard immediately after the alias caused both versions to read every snapshot before the first write. This led to the guarded counterexample in the [state note](../skills/scala-functional-style/references/state.md). The comparison outputs predate that clarification.

## Repeat the check

Use two new directories outside this checkout. Copy only Batch.scala to each, then copy the contents of the skill folder from commit `315414e` to one. Give the same task and restrictions to fresh sessions with the same model. Keep each first answer. From the repository root, run `python3 check.py /path/to/Batch.scala` on each reviewed answer. Compare evaluation order, failure handling and ownership of mutation alongside the test outcomes.
