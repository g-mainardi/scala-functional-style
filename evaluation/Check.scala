import Batch.*

@main def checkBatch(): Unit =
  val a = Item("a", 2)
  val b = Item("b", 3)
  val c = Item("c", 1)
  assert(load(Nil, 2) == (Nil, Nil))
  assert(load(List(a, b, c), 3) == (List(a), List(b, c)))
  assert(load(List(a, a, b), 4) == (List(a, a), List(b)))
  assert(load(List(c), 0) == (Nil, List(c)))
  val many = List.fill(100000)(a)
  assert(load(many, 200000) == (many, Nil))
  println("load passed")

  def unexpected(): Option[String] = sys.error("eager lookup")
  assert(limit(Some("0"), unexpected) == Right(0))
  assert(limit(Some("?"), unexpected) == Left("malformed"))
  assert(limit(Some("-1"), unexpected) == Left("negative"))
  assert(limit(None, () => None) == Left("unset"))
  var count = 0
  assert(limit(None, () => { count += 1; Some("5") }) == Right(5))
  assert(count == 1)
  println("limit passed")

  var trace = Vector.empty[String]
  def pending(): List[String] =
    val previous = trace.lastOption
    trace :+= "read"
    previous match
      case None => List("a", "a", "b")
      case Some("1b") => Nil
      case Some("read") => List("c")
      case _ => sys.error("unexpected order")
  def send(pass: Int, id: String): Unit = trace :+= s"$pass$id"
  dispatch(0, pending, send)
  dispatch(-1, pending, send)
  assert(trace.isEmpty)
  dispatch(3, pending, send)
  assert(trace == Vector("read", "1a", "1a", "1b", "read", "read", "3c"))
  println("dispatch passed")

  val listener = new Listener
  assert(listener.winner.isEmpty)
  List(c, a, Item("tie", 2)).foreach(listener.onItem)
  assert(listener.winner.contains("a"))
  List(b, c).foreach(listener.onItem)
  assert(listener.winner.contains("b"))
  val other = new Listener
  other.onItem(Item("invalid", -1))
  assert(other.winner.isEmpty)
  other.onItem(Item("", 0))
  assert(other.winner.contains(""))
  println("listener passed")
