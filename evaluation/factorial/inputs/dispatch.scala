def dispatch(ids: List[Int], claim: Int => Boolean, send: Int => Unit): Unit = {
  var rest = ids
  while (rest.nonEmpty) {
    val id = rest.head
    if (claim(id)) send(id)
    rest = rest.tail
  }
}
