def events(input: List[(String, Int)]): List[String] = {
  var out = List.empty[String]
  for (pair <- input) {
    if (pair._2 > 0) out = out :+ pair._1
  }
  out
}
