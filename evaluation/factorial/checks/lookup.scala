var trace = Vector.empty[String]
def read(key: String): Option[Int] = {
  trace :+= key
  key match {
    case "ok" => Some(0)
    case "boom" => throw new IllegalStateException()
    case _ => None
  }
}
assert(lookup(Nil, read) == None && trace.isEmpty)
assert(lookup(List("a", "a", "ok", "boom"), read) == Some(0))
assert(trace == Vector("a", "a", "ok"))
trace = Vector.empty
assert(lookup(List("b", "c"), read).isEmpty)
assert(trace == Vector("b", "c"))
assert(lookup(List.fill(30000)("a"), _ => None).isEmpty)
