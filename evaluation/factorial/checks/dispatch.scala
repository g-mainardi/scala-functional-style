var trace = Vector.empty[String]
def claim(id: Int): Boolean = {
  val ok = id != 3 && !trace.lastOption.contains("s" + id)
  trace :+= "c" + id
  ok
}
def send(id: Int): Unit = trace :+= "s" + id
dispatch(Nil, claim, send)
assert(trace.isEmpty)
dispatch(List(1,1,3,2), claim, send)
assert(trace == Vector("c1", "s1", "c1", "c3", "c2", "s2"))
trace = Vector.empty
val failure = new IllegalArgumentException()
val result = scala.util.Try(dispatch(List(5,6), claim, _ => throw failure))
assert(result.failed.toOption.contains(failure) && trace == Vector("c5"))
