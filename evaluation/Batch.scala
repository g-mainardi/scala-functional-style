object Batch:
  final case class Item(id: String, units: Int)

  // Input sizes are positive. Stop at the first item that will not fit.
  def load(items: List[Item], capacity: Int): (List[Item], List[Item]) =
    var rest = items
    var taken = List.empty[Item]
    var space = capacity
    while rest.nonEmpty && rest.head.units <= space do
      space -= rest.head.units
      taken = taken :+ rest.head
      rest = rest.tail
    (taken, rest)

  // A malformed primary value is an error. Only absence permits a lookup.
  def limit(primary: Option[String], lookup: () => Option[String]): Either[String, Int] =
    var text = primary
    if text.isEmpty then text = lookup()
    if text.isEmpty then return Left("unset")
    val parsed = text.get.toIntOption
    if parsed.isEmpty then return Left("malformed")
    if parsed.get < 0 then return Left("negative")
    Right(parsed.get)

  // Refresh pending IDs at the start of each pass, even if the previous pass was empty.
  def dispatch(passes: Int, pending: () => List[String], send: (Int, String) => Unit): Unit =
    var index = 0
    while index < passes do
      index += 1
      val snapshot = pending()
      for id <- snapshot do send(index, id)

  // API called by a single-threaded listener. Return the first ID seen at the maximum size.
  final class Listener:
    private var largest = -1
    private var best = ""
    def onItem(item: Item): Unit =
      if item.units > largest then
        largest = item.units
        best = item.id
    def winner: Option[String] =
      if largest < 0 then None else Some(best)
