---
title: "math"
description: "Mutlak değer, küçük, büyük, üs, yuvarlama ve karekök."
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
| `double sqrt(n : double)` | karekök; negatif sayıda sayı değil (`-nan` yazılır) |
| `double pow(base : double, exponent : double)` | `base` üssü `exponent` |
| `double floor(n : double)` | aşağıdaki ilk tam sayı |
| `double ceil(n : double)` | yukarıdaki ilk tam sayı |
| `double round(n : double)` | en yakın tam sayı; buçuklar sıfırdan uzağa |
| `PI`, `E` | iki sabit, `double` |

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

## Üs, yuvarlama ve sabitler

```saqut title="round.sqt"
import { pow, floor, ceil, round, PI } from "math";

int main() {
    print(pow(2.0, 10.0).toString());
    print(floor(2.5).toString());
    print(ceil(2.5).toString());
    print(round(2.5).toString());
    print(round(-2.5).toString());

    let radius : double = 2.0;
    print((PI * pow(radius, 2.0)).toString());
    return 0;
}
```

```text output
1024
2
3
3
-3
12.566370614359172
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

