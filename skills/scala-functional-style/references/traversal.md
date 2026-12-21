# What does one step consume?

Write down what must be true after processing a prefix. A recursive definition can make the empty case and the next step clear. Then look for the corresponding library operation, as in lab 06.

A queue releases only its initial ready items. Filtering the whole queue would let a later item skip the first blocked one.

```scala
final case class Job(id: Int, ready: Boolean)
val queue = List(Job(1, true), Job(2, false), Job(3, true))
val (released, waiting) = queue.span(_.ready)
assert(released.map(_.id) == List(1))
assert(waiting.map(_.id) == List(2, 3))
```

Use `partition` when every item should be classified. Use `collect` for a partial transformation, `map` for one result per input and `flatMap` when each input contributes zero or more results.

## Ordered accumulation

Use `foldLeft` with the original initial state when each step depends on the state so far. The two branches below distinguish rejecting an update from resetting the state. Preserve the old value on a rejected step even when it is different from the seed.

```scala
def longest(initial: String, words: List[String]): String =
  words.foldLeft(initial) { (best, word) =>
    if word.length > best.length then word else best
  }

assert(longest("base", Nil) == "base")
assert(longest("", List("red", "x", "sky")) == "red")
assert(longest("a", List("bb", "ccc")) == "ccc")
```

Use a local @tailrec loop when the next input depends on the evolving state and no simple traversal fits. For a tree, first match its constructors and consider maximum depth before relying on recursion. Avoid repeated append to a linked list.

## Is the traversal itself part of the problem?

A right fold can build a list from its suffix without repeated append. Use the direct library operation in application code. Here the fold explains which side of the accumulator receives each value.

```scala
val names = List("Ada", "", "Bo")
val kept = names.foldRight(List.empty[String]) { (name, tail) =>
  if name.isEmpty then tail else name :: tail
}
assert(kept == names.filter(_.nonEmpty))
assert(kept == List("Ada", "Bo"))
```

For a recursive data type, express the result for each constructor. If the depth is unbounded, a work list can replace the call stack. Here a branch is an ordered choice, so the left child goes first. A full fold would visit the remaining alternatives even after a match.

```scala
enum Route:
  case Endpoint(id: Int)
  case Choice(first: Route, backup: Route)

import Route.*
@scala.annotation.tailrec
def available(todo: List[Route], open: Set[Int]): Option[Int] = todo match
  case Nil => None
  case Endpoint(id) :: rest =>
    if open.contains(id) then Some(id) else available(rest, open)
  case Choice(first, backup) :: rest => available(first :: backup :: rest, open)

val routes = List(Choice(Endpoint(2), Endpoint(1)))
assert(available(routes, Set(1, 2)) == Some(2))
assert(available(routes, Set.empty).isEmpty)
```

## First successful transformation

Use `find` to return an input and `exists` for a Boolean. If a probe returns `Option[B]`, use an iterator to call it once per visited item. Each success contributes one element and each failure contributes none. Flatten lazily with `flatMap`, then pull at most one element with `nextOption()`. A strict list would run the probe even after a success.

```scala
def firstMatch[A, B](items: List[A], probe: A => Option[B]): Option[B] =
  items.iterator.flatMap(probe).nextOption()

val visited = List("?", "12", "stop")
def parse(s: String): Option[Int] =
  if s == "stop" then sys.error("read past the answer") else s.toIntOption
assert(firstMatch(visited, parse).contains(12))
assert(firstMatch(List("?", "-"), parse).isEmpty)
assert(firstMatch(List.empty[String], parse).isEmpty)
```
