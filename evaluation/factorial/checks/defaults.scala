var calls = 0
def fallback(): String = { calls += 1; " raw " }
assert(defaults(Some(" yes "), fallback) == "yes" && calls == 0)
assert(defaults(Some(" \t "), fallback) == " raw " && calls == 1)
assert(defaults(None, fallback) == " raw " && calls == 2)
assert(defaults(Some(""), fallback) == " raw " && calls == 3)
