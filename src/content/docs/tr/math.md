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
| `double sqrt(n : double)` | karekök; negatif sayıda sonuç sayı değildir (NaN) |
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

    let radius = 2.0;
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

## Diğer fonksiyonlar

Aynı modülde öteki bilinen fonksiyonlar da vardır. Tabloda başka yazmıyorsa `double` alır ve verir; açılar **radyan** cinsindendir (tam tur `2 * PI`).

| İmza | Ne verir |
|---|---|
| `sin`, `cos`, `tan`, `asin`, `acos`, `atan` `(n)` | trigonometri ve tersleri |
| `atan2(y, x)` | `(x, y)` noktasının açısı |
| `sinh`, `cosh`, `tanh` `(n)` | hiperbolik fonksiyonlar |
| `toRadians(degrees)`, `toDegrees(radians)` | açının birimini değiştirir |
| `exp(n)`, `log(n)`, `log2(n)`, `log10(n)` | `E` üssü `n`; logaritmalar |
| `log1p(n)`, `expm1(n)` | `log(1 + n)` ve `exp(n) - 1`, küçük `n` için daha kesin |
| `cbrt(n)`, `hypot(a, b)` | küp kök; dik üçgenin uzun kenarı |
| `trunc(n)`, `fract(n)` | tam kısım ve kesir kısmı |
| `lerp(a, b, t)` | `a` ile `b` arasındaki nokta; `t` 0 ise `a`, 1 ise `b` |

```saqut title="math.sqt"
import { sin, cos, tan, asin, acos, atan, atan2, sinh, cosh, tanh, PI } from "math";
import { exp, log, log2, log10, log1p, expm1, cbrt, hypot, trunc, fract, lerp, toRadians, toDegrees } from "math";

int main() {
    print(sin(PI / 2.0).toString());
    print(cos(0.0).toString());
    print(tan(0.0).toString());
    print(asin(1.0).toString());
    print(acos(1.0).toString());
    print(atan(1.0).toString());
    print(atan2(1.0, 1.0).toString());
    print((sinh(0.0) + cosh(0.0) + tanh(0.0)).toString());
    print(exp(1.0).toString());
    print(log(1.0).toString());
    print(log2(8.0).toString());
    print(log10(1000.0).toString());
    print(log1p(0.0).toString());
    print(expm1(0.0).toString());
    print(cbrt(27.0).toString());
    print(hypot(3.0, 4.0).toString());
    print(trunc(-2.7).toString());
    print(fract(2.75).toString());
    print(lerp(10.0, 20.0, 0.25).toString());
    print(toRadians(180.0).toString());
    print(toDegrees(PI).toString());
    return 0;
}
```

```text output
1
1
0
1.5707963267948966
0
0.7853981633974483
0.7853981633974483
1
2.718281828459045
0
3
3
0
0
3.0000000000000004
5
-2
0.75
12.5
3.141592653589793
180
```

`double` ile hesaplar kesin değildir; yukarıdaki 27'nin küp kökü buna bir örnektir.

## Tam sayılar, bitler ve sınırlar

| İmza | Ne verir |
|---|---|
| `sign(n)`: `int`, `long`, `double`, `decimal` | -1, 0 ya da 1 |
| `mod(a, b)`: `int`, `long`, `double` | pozitif `b` için hiç negatif olmayan kalan; `%` ise `a`'nın işaretini taşır |
| `clamp(value, low, high)`: `int`, `long`, `double`, `decimal` | sınırların arasında tutulan değer |
| `gcd(a, b)`, `lcm(a, b)`: `int`, `long` | en büyük ortak bölen, en küçük ortak kat |
| `countOnes`, `leadingZeros`, `trailingZeros` `(value)`: `uint`, `ulong` | bit sayıları |
| `rotateLeft`, `rotateRight` `(value, count)`: `uint`, `ulong` | bitleri döndürerek kaydırır |
| `isNaN`, `isInfinite`, `isFinite` `(n : double)` | sayının ne tür olduğu |
| `ulong bitsOf(double)`, `double fromBits(ulong)` | bir `double`'ın 64 biti ve geri dönüşü |
| `INFINITY`, `NAN` | `double` sabitleri |
| `INT_MIN`, `INT_MAX`, `LONG_MIN`, `LONG_MAX`, `DOUBLE_MAX`, `DOUBLE_EPSILON` | tiplerin sınırları |

`abs`, `min` ve `max` `decimal` ile de çalışır.

```saqut title="ints.sqt"
import { sign, mod, clamp, gcd, lcm, countOnes, leadingZeros, trailingZeros, rotateLeft, rotateRight, isNaN, isInfinite, isFinite, bitsOf, fromBits, sqrt } from "math";
import { INFINITY, NAN, INT_MIN, INT_MAX, LONG_MIN, LONG_MAX, DOUBLE_MAX, DOUBLE_EPSILON } from "math";

int main() {
    print(sign(-9));
    print(mod(-7, 3));
    print(-7 % 3);
    print(clamp(15, 0, 10));
    print(gcd(12, 18));
    print(lcm(4, 6));
    let bits : uint = 8;
    print(countOnes(bits));
    print(leadingZeros(bits));
    print(trailingZeros(bits));
    print(rotateLeft(bits, 30).toString());
    print(rotateRight(bits, 4).toString());
    print(isNaN(sqrt(-1.0)).toString());
    print(isInfinite(INFINITY).toString());
    print(isFinite(NAN).toString());
    print(bitsOf(1.0).toString());
    print(fromBits(bitsOf(2.5)).toString());
    print(INT_MIN);
    print(INT_MAX);
    print(LONG_MIN.toString());
    print(LONG_MAX.toString());
    print(DOUBLE_MAX.toString());
    print(DOUBLE_EPSILON.toString());
    return 0;
}
```

```text output
-1
2
-1
10
6
12
1
28
3
2
2147483648
true
true
false
4607182418800017408
2.5
-2147483648
2147483647
-9223372036854775808
9223372036854775807
1.7976931348623157e+308
2.220446049250313e-16
```

```saqut title="decmath.sqt"
import { abs, min, max, sign, clamp } from "math";

int main() {
    let a : decimal = -2.5;
    let b : decimal = 1.5;
    print(abs(a).toString());
    print(min(a, b).toString());
    print(max(a, b).toString());
    print(sign(a).toString());
    print(clamp(a, -1.0 as decimal, 1.0 as decimal).toString());
    return 0;
}
```

```text output
2.5
-2.5
1.5
-1
-1
```
