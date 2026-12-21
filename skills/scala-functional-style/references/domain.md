# Which values can exist?

Use an enum when the data carried by a value depends on its case. A record with a status string and optional fields can admit a failed result without a reason. A product type is enough when all fields coexist. If an external format allows inconsistent combinations, validate it at the boundary and preserve its wire format.

```scala
enum Delivery:
  case Sent(receipt: String)
  case Rejected(reason: String)

object Delivery:
  extension (delivery: Delivery)
    def message: String = delivery match
      case Sent(id)      => s"Receipt $id"
      case Rejected(why) => s"Rejected because $why"

assert(Delivery.Sent("A").message == "Receipt A")
assert(Delivery.Rejected("full").message == "Rejected because full")
```

Prefer an exhaustive match for a closed set of alternatives. For a single primitive with an invariant, an opaque type can restrict construction while leaving its representation private. Use an ordinary parameter when there is no distinct concept to protect.

## Does the invariant belong to a value?

Expose a checked constructor for a value whose representation could otherwise be confused with another quantity. The type stays distinct outside its defining object. Use the application's existing error channel when callers need to know why validation failed.

```scala
object Ports:
  opaque type Port = Int
  def from(n: Int): Option[Port] = Option.when(n >= 1 && n <= 65535)(n)
  extension (p: Port) def render: String = p.toString

import Ports.*
assert(from(0).isEmpty)
assert(from(65535).map(_.render).contains("65535"))
assert(from(65536).isEmpty)
```
