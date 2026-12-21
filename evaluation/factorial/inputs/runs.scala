def runs(values: List[Int]): List[Int] = {
  var kept = List.empty[Int]
  for (x <- values) {
    if (kept.isEmpty || kept.head != x) kept = x :: kept
  }
  kept.reverse
}
