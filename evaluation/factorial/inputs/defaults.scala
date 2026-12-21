def defaults(primary: Option[String], backup: () => String): String = {
  if (primary.isDefined) {
    val text = primary.get.trim
    if (text.nonEmpty) return text
  }
  backup()
}
