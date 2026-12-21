def labels(values: List[String]): List[String] = {
  var result = List.empty[String]
  for (value <- values) {
    val label = value.trim
    if (label.nonEmpty) result = result :+ label
  }
  result
}
