def lookup(keys: List[String], read: String => Option[Int]): Option[Int] = {
  var rest = keys
  while (rest.nonEmpty) {
    val found = read(rest.head)
    if (found.isDefined) return found
    rest = rest.tail
  }
  None
}
