# What varies between calls?

If the traversal stays the same and only a decision changes, pass that decision as a function. Put the stable input first when partial application gives a useful name to the remaining operation. Here, trimming precedes validation. Swapping the order would accept a whitespace-only label.

```scala
def longEnough(min: Int)(value: String): Boolean = value.length >= min

val clean: String => String = _.trim
val valid = clean.andThen(longEnough(1))
val labels = List("", " ", " xy ")
assert(labels.filter(valid) == List(" xy "))
assert(labels.map(clean).filter(longEnough(1)) == List("xy"))
```

A predicate decides which original elements remain. To return transformed strings, use `map` before `filter`. With a string-valued function, `flatMap` would split each result into characters. Keep the transformation order explicit if one function can fail or perform I/O.

## When the type selects the operation

Use a type class when a generic algorithm needs a capability with a natural instance for each type. First look for a standard capability such as `Ordering`. Use a context bound when the implementation just passes the evidence on. Name a `using` parameter when calling its methods.

```scala
final case class Revision(number: Int)
given byNumber: Ordering[Revision] = Ordering.by[Revision, Int](_.number)

def newest[A: Ordering](values: List[A]): Option[A] = values.maxOption
def later[A](a: A, b: A)(using order: Ordering[A]): A =
  if order.gteq(a, b) then a else b

val revisions = List(Revision(2), Revision(1))
assert(newest(revisions).contains(Revision(2)))
assert(newest(List.empty[Revision]).isEmpty)
assert(later(Revision(1), Revision(2))(using byNumber.reverse) == Revision(1))
```

If several policies are equally plausible, make the choice visible at the call site. A function parameter is usually enough for a one-off policy. Reserve a new type class for operations that recur across unrelated types.
