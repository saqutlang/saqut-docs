---
title: "math"
description: "Absolute value, smaller, larger and square root."
---

The `math` module has small number functions. It is imported by name.

```saqut title="first.sqt"
import { abs, min, max, sqrt } from "math";

int main() {
    print(abs(-5));
    print(min(3, 9));
    print(max(3, 9));
    print(sqrt(16.0).toString());
    return 0;
}
```

```text output
5
3
9
4
```

| Signature | What it gives |
|---|---|
| `abs(n)` for `int`, `long`, `double` | the value without its sign |
| `min(a, b)` for `int`, `long`, `double` | the smaller one |
| `max(a, b)` for `int`, `long`, `double` | the larger one |
| `double sqrt(n : double)` | the square root; NaN for a negative number |

Both arguments of `min` and `max` have the same type.

```saqut title="types.sqt"
import { abs, max } from "math";

int main() {
    let big : long = -5000000000;
    print(abs(big).toString());
    print(max(1.5, 2.5).toString());
    return 0;
}
```

```text output
5000000000
2.5
```

## The one value without an answer

The smallest `int` has no positive counterpart, so `abs` cannot give it one. The result wraps back to the same number; with `--debug` the program panics instead:

```saqut title="over.sqt"
import { abs } from "math";

int main() {
    print(abs(int.min));
    return 0;
}
```

```text output
-2147483648
```

`pow`, `floor`, `ceil`, `round`, `PI` and `E` are planned for [alpha.1](/roadmap/).
