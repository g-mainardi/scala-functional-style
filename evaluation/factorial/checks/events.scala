assert(events(Nil) == Nil)
assert(events(List("a" -> 0, "b" -> -2)) == Nil)
assert(events(List("z" -> 3, "a" -> 0, "" -> 1, "z" -> 2, "c" -> 4)) == List("z", "", "z", "c"))
assert(events(List.fill(4000)(" b " -> 2)) == List.fill(4000)(" b "))
