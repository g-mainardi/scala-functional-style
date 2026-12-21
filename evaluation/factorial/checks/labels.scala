assert(labels(Nil) == Nil)
assert(labels(List("", " ", "\t")) == Nil)
assert(labels(List(" a ", "B", "a", " \t", " z z ")) == List("a", "B", "a", "z z"))
assert(labels(List.fill(4000)(" x ")) == List.fill(4000)("x"))
