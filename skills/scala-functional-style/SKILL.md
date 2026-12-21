---
name: scala-functional-style
description: Write, refactor or review functional Scala 3 using UniBo PPS examples. Use for domain types, traversals, policy selection, fallible programs and effectful callbacks. Skip formatting-only changes.
license: MIT
---

# Functional Scala 3

Before rewriting a loop, identify its seed, update, stopping condition and observable calls. Preserve the signature and the project's Scala version. Trace one input on which a tempting simplification gives a different result. Check the empty input and a rejected element followed by a valid one.

- Prefer immutable values and library operations. Keep a direct conditional for a binary choice and use exhaustive matching for distinct cases.
- If an update is guarded, copy both branches into the step. A skipped update keeps the previous state. Check which value is returned after a transformation.
- For callbacks, preserve order, count and the point where work stops. Choose a lazy traversal when later calls must be skipped. Keep dependent effects together in the same iteration.

Use the section that matches the decision at hand.

- [Domain types](references/domain.md) covers mutually exclusive cases, validated values, exhaustive matching and companion extensions.
- [Functions and policies](references/functions.md) covers higher-order functions, currying, composition, type classes and contextual arguments.
- [Traversal](references/traversal.md) covers a prefix versus a partition, left and right folds, structural recursion and early termination.
- [Absence and errors](references/outcomes.md) covers fallback, exception boundaries, dependent steps and the difference between sequencing and enumerating.
- [State and effects](references/state.md) covers immutable transitions, callback ownership, delegation, deferred I/O and the timing of reads.

Use the standard library when it supplies the operation. Course implementations of lists, optional values and monads expose how they work. Introduce a new abstraction when the domain needs it. The worked examples are original adaptations. Consult the [PPS sources](references/sources.md) only to trace an example or study the original exercise. The notes work offline.

For a review, describe a specific consequence and the smallest correction. Leave clear, correct code alone. For a change, run the project's checks and exercise an input that distinguishes the new implementation from a plausible wrong one.
