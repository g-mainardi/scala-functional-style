def stock(initial: Int, changes: List[Int]): Int = {
  var current = initial
  for (change <- changes) {
    if (current + change >= 0) current += change
  }
  current
}
