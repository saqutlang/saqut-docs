---
title: "math"
description: "Mutlak değer, küçüğü, büyüğü ve karekök."
---

`math` modülünde küçük sayı fonksiyonları vardır. Adıyla içe aktarılır.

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

| İmza | Verdiği |
|---|---|
| `int`, `long`, `double` için `abs(n)` | işaretsiz değer |
| `int`, `long`, `double` için `min(a, b)` | küçük olan |
| `int`, `long`, `double` için `max(a, b)` | büyük olan |
| `double sqrt(n : double)` | karekök; negatif sayıda NaN |

`min` ve `max`'ın iki argümanı aynı tipte olur.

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

## Yanıtı olmayan tek değer

En küçük `int`'in pozitif karşılığı yoktur; `abs` ona bir karşılık veremez. Sonuç başa sarıp aynı sayı olur; `--debug` ile program panic verir:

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

`pow`, `floor`, `ceil`, `round`, `PI` ve `E` [alpha.1](/tr/roadmap/) için planlanıyor.
