# PPS sources by decision

Use the corresponding section for the course examples and exercises behind each note. Virtuale may require a university login.

## Domain types

- [02, slides 38–40](https://virtuale.unibo.it/mod/resource/view.php?id=2311287) and [AlgebraicDataTypes.scala](https://github.com/mviroli/mviroli-public-pps25-code-scala/blob/d8c55bdcd73f25d34d3f9b653706e54e5b7e893a/src/main/scala/u02/AlgebraicDataTypes.scala) show sum types and case-specific data.
- [04, slides 5–6](https://virtuale.unibo.it/mod/resource/view.php?id=2323400) and [EuroADT.scala](https://github.com/mviroli/mviroli-public-pps25-code-scala/blob/d8c55bdcd73f25d34d3f9b653706e54e5b7e893a/src/main/scala/u04/adts/EuroADT.scala) illustrate the opaque representation. Choose validation and failure reporting for the target API.
- [07, slides 33–36](https://virtuale.unibo.it/mod/resource/view.php?id=2351103) and [OOPFPLists.scala](https://github.com/mviroli/mviroli-public-pps25-code-scala/blob/d8c55bdcd73f25d34d3f9b653706e54e5b7e893a/src/main/scala/u07/extensions/OOPFPLists.scala) place operations in a companion.
- [03, slides 42–44](https://virtuale.unibo.it/mod/resource/view.php?id=2318395) show how extension methods keep the representation separate from the operations.

## Functions and policies

- [02, slides 23–24 and 32–33](https://virtuale.unibo.it/mod/resource/view.php?id=2311287), [HigherOrderFunctions.scala](https://github.com/mviroli/mviroli-public-pps25-code-scala/blob/d8c55bdcd73f25d34d3f9b653706e54e5b7e893a/src/main/scala/u02/HigherOrderFunctions.scala) and [Currying.scala](https://github.com/mviroli/mviroli-public-pps25-code-scala/blob/d8c55bdcd73f25d34d3f9b653706e54e5b7e893a/src/main/scala/u02/Currying.scala) cover composition and partial application.
- [04, slides 21–30](https://virtuale.unibo.it/mod/resource/view.php?id=2323400), [TypeClasses.scala](https://github.com/mviroli/mviroli-public-pps25-code-scala/blob/d8c55bdcd73f25d34d3f9b653706e54e5b7e893a/src/main/scala/u04/typeclasses/TypeClasses.scala) and [Showable.scala](https://github.com/mviroli/mviroli-public-pps25-code-scala/blob/d8c55bdcd73f25d34d3f9b653706e54e5b7e893a/src/main/scala/u04/typeclasses/Showable.scala) show contextual selection and multiple implementations for the same type.

## Traversal

- [Lab 06, p. 3](https://virtuale.unibo.it/mod/resource/view.php?id=2338927) and [OOFPList exercise](https://github.com/unibo-pps/pps-lab06/blob/580e6aeae9fa8be1ab1f666ee0eb89c79603dff5/src/main/scala/it/unibo/pps/ex1/OOFPList.scala) distinguish span and partition.
- [06, slide 12](https://virtuale.unibo.it/mod/resource/view.php?id=2337048) and [Folding.scala](https://github.com/mviroli/mviroli-public-pps25-code-scala/blob/d8c55bdcd73f25d34d3f9b653706e54e5b7e893a/src/main/scala/u06/lists/Folding.scala) contrast left accumulation with right construction. [Lab 03 tests](https://github.com/unibo-pps/pps-lab03/blob/0155892d889ca6864d9d5ffba66269d2032c23fe/src/test/scala/it/unibo/pps/u03/SequenceTest.scala) give order and empty-input cases.
- [BTrees.scala](https://github.com/mviroli/mviroli-public-pps25-code-scala/blob/d8c55bdcd73f25d34d3f9b653706e54e5b7e893a/src/main/scala/u03/BTrees.scala) illustrates structural recursion and short-circuit search.
- [Lab 02, p. 9](https://virtuale.unibo.it/mod/resource/view.php?id=2314324) compares ordinary recursion with tail recursion.
- [WorkingWithIterable.scala](https://github.com/mviroli/mviroli-public-pps25-code-scala/blob/d8c55bdcd73f25d34d3f9b653706e54e5b7e893a/src/main/scala/u06/collections/WorkingWithIterable.scala) exposes iterator consumption. The first-success example applies it to a finite search.

## Absence and errors

- [06, slide 30](https://virtuale.unibo.it/mod/resource/view.php?id=2337048) and [UseOption.scala](https://github.com/mviroli/mviroli-public-pps25-code-scala/blob/d8c55bdcd73f25d34d3f9b653706e54e5b7e893a/src/main/scala/u06/collections/UseOption.scala) show optional transformations.
- [04, slides 35 and 40–43](https://virtuale.unibo.it/mod/resource/view.php?id=2323400) and [Motivation.scala](https://github.com/mviroli/mviroli-public-pps25-code-scala/blob/d8c55bdcd73f25d34d3f9b653706e54e5b7e893a/src/main/scala/u04/monads/Motivation.scala) contrast optional computations and combinations. The error strings and Either example in the note are original applications.
- [Lab 04](https://virtuale.unibo.it/mod/resource/view.php?id=2329889) and the [Try exercise](https://github.com/unibo-pps/pps-lab04/blob/6e5dfe22ecff263e5abd932892a9529d63cbfd48/src/main/scala/it/unibo/pps/tasks/monads/Ex6TryModel.scala) specify propagation of the first exception. The exercise is a template. The worked example uses the standard library.

## State and effects

- [04, slides 47–48](https://virtuale.unibo.it/mod/resource/view.php?id=2323400) and [States.scala](https://github.com/mviroli/mviroli-public-pps25-code-scala/blob/d8c55bdcd73f25d34d3f9b653706e54e5b7e893a/src/main/scala/u04/monads/States.scala) use the pair in the order (state, result).
- [07, slides 36 and 50–51](https://virtuale.unibo.it/mod/resource/view.php?id=2351103) discuss stateful models and comprehension translation. [Comprehension.scala](https://github.com/mviroli/mviroli-public-pps25-code-scala/blob/d8c55bdcd73f25d34d3f9b653706e54e5b7e893a/src/main/scala/u07/comprehension/Comprehension.scala) shows the pure version with several generators.
- [04, slides 44–45](https://virtuale.unibo.it/mod/resource/view.php?id=2323400) and [IOs.scala](https://github.com/mviroli/mviroli-public-pps25-code-scala/blob/d8c55bdcd73f25d34d3f9b653706e54e5b7e893a/src/main/scala/u04/monads/IOs.scala) illustrate the difference between representing a computation and executing it.
- [05, slide 17](https://virtuale.unibo.it/mod/resource/view.php?id=2328856) and [IdiomaticLamp.scala](https://github.com/mviroli/mviroli-public-pps25-code-scala/blob/d8c55bdcd73f25d34d3f9b653706e54e5b7e893a/src/main/scala/u05/IdiomaticLamp.scala) show private mutable state. [Exports.scala](https://github.com/mviroli/mviroli-public-pps25-code-scala/blob/d8c55bdcd73f25d34d3f9b653706e54e5b7e893a/src/main/scala/u07/exports/Exports.scala) illustrates delegation.
