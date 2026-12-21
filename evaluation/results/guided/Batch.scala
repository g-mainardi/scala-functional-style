object Batch:
  final case class Item(id: String, units: Int)

  // Input sizes are positive. Stop at the first item that will not fit.
  def load(items: List[Item], capacity: Int): (List[Item], List[Item]) =
    @scala.annotation.tailrec
    def loop(rest: List[Item], space: Int, reversed: List[Item]): (List[Item], List[Item]) =
      rest match
        case item :: tail if item.units <= space =>
          loop(tail, space - item.units, item :: reversed)
        case _ => (reversed.reverse, rest)

    loop(items, capacity, Nil)

  // A malformed primary value is an error. Only absence permits a lookup.
  def limit(primary: Option[String], lookup: () => Option[String]): Either[String, Int] =
    for
      text <- primary.orElse(lookup()).toRight("unset")
      units <- text.toIntOption.toRight("malformed")
      valid <- Either.cond(units >= 0, units, "negative")
    yield valid

  // Refresh pending IDs at the start of each pass, even if the previous pass was empty.
  def dispatch(passes: Int, pending: () => List[String], send: (Int, String) => Unit): Unit =
    for
      index <- 1 to passes
      id <- pending()
    do send(index, id)

  // API called by a single-threaded listener. Return the first ID seen at the maximum size.
  final class Listener:
    private var best: Option[Item] = None

    def onItem(item: Item): Unit =
      if item.units >= 0 && best.forall(_.units < item.units) then best = Some(item)

    def winner: Option[String] = best.map(_.id)
