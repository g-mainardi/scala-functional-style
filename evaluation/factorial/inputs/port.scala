def port(raw: Option[String]): Either[String, Int] = {
  if (raw.isEmpty) return Left("absent")
  val value = raw.get.toIntOption
  if (value.isEmpty) return Left("syntax")
  if (value.get < 1 || value.get > 65535) return Left("range")
  Right(value.get)
}
