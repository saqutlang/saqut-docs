---
title: "math"
description: "Mutlak değer, küçük, büyük, üs, yuvarlama ve karekök."
tableOfContents:
  maxHeadingLevel: 4
---

`math` modülünde küçük sayı fonksiyonları vardır. Adıyla içe aktarılır.

## Başvuru

Her ad `"math"`'tan import ister. Açılar radyandır (tam tur `2 * [`PI`](/tr/math/#pi)`). Başka tip yazmayan fonksiyonlar `double` alır ve verir.

### abs

```saqut signature
int abs(n : int)
long abs(n : long)
double abs(n : double)
decimal abs(n : decimal)
```

Sayının işaretsiz hali. En küçük `int` ya da `long` için taşar: `--debug` ile panik, yoksa sayının kendisi.

**Parametreler**

- **n** (`int` ya da `long` ya da `double` ya da `decimal`): sayı

### min

```saqut signature
int min(a : int, b : int)
long min(a : long, b : long)
double min(a : double, b : double)
decimal min(a : decimal, b : decimal)
```

Aynı tipte iki sayının küçüğü.

**Parametreler**

- **a** (`int` ya da `long` ya da `double` ya da `decimal`): birinci sayı
- **b** (`int` ya da `long` ya da `double` ya da `decimal`): ikinci sayı

### max

```saqut signature
int max(a : int, b : int)
long max(a : long, b : long)
double max(a : double, b : double)
decimal max(a : decimal, b : decimal)
```

Aynı tipte iki sayının büyüğü.

**Parametreler**

- **a** (`int` ya da `long` ya da `double` ya da `decimal`): birinci sayı
- **b** (`int` ya da `long` ya da `double` ya da `decimal`): ikinci sayı

### sqrt

```saqut signature
double sqrt(n : double)
```

Karekök; negatif sayıda NaN.

**Parametreler**

- **n** (`double`): sayı

### pow

```saqut signature
double pow(base : double, exponent : double)
```

`base` üzeri `exponent`.

**Parametreler**

- **base** (`double`): taban
- **exponent** (`double`): üs

### floor

```saqut signature
double floor(n : double)
```

Aşağıdaki en yakın tam sayı.

**Parametreler**

- **n** (`double`): sayı

### ceil

```saqut signature
double ceil(n : double)
```

Yukarıdaki en yakın tam sayı.

**Parametreler**

- **n** (`double`): sayı

### round

```saqut signature
double round(n : double)
```

En yakın tam sayı; yarımlar sıfırdan uzağa gider.

**Parametreler**

- **n** (`double`): sayı

### PI

```saqut signature
const PI : double = 3.141592653589793
```

Pi sayısı.

### E

```saqut signature
const E : double = 2.718281828459045
```

Doğal logaritmanın tabanı.

### sin

```saqut signature
double sin(n : double)
```

Açının sinüsü; sonsuzda NaN.

**Parametreler**

- **n** (`double`): radyan cinsinden açı

### cos

```saqut signature
double cos(n : double)
```

Açının kosinüsü; sonsuzda NaN.

**Parametreler**

- **n** (`double`): radyan cinsinden açı

### tan

```saqut signature
double tan(n : double)
```

Açının tanjantı; sonsuzda NaN.

**Parametreler**

- **n** (`double`): radyan cinsinden açı

### asin

```saqut signature
double asin(n : double)
```

Sinüsü `n` olan açı, -PI/2 ile PI/2 arası; -1 ile 1 dışında NaN.

**Parametreler**

- **n** (`double`): sayı

### acos

```saqut signature
double acos(n : double)
```

Kosinüsü `n` olan açı, 0 ile PI arası; -1 ile 1 dışında NaN.

**Parametreler**

- **n** (`double`): sayı

### atan

```saqut signature
double atan(n : double)
```

Tanjantı `n` olan açı, -PI/2 ile PI/2 arası.

**Parametreler**

- **n** (`double`): sayı

### atan2

```saqut signature
double atan2(y : double, x : double)
```

`(x, y)` noktasının açısı, -PI ile PI arası. Önce `y` yazılır.

**Parametreler**

- **y** (`double`): dikey bileşen
- **x** (`double`): yatay bileşen

### sinh

```saqut signature
double sinh(n : double)
```

Hiperbolik sinüs.

**Parametreler**

- **n** (`double`): sayı

### cosh

```saqut signature
double cosh(n : double)
```

Hiperbolik kosinüs.

**Parametreler**

- **n** (`double`): sayı

### tanh

```saqut signature
double tanh(n : double)
```

Hiperbolik tanjant.

**Parametreler**

- **n** (`double`): sayı

### exp

```saqut signature
double exp(n : double)
```

`E` üzeri `n`.

**Parametreler**

- **n** (`double`): sayı

### log

```saqut signature
double log(n : double)
```

Doğal logaritma; 0 için -INFINITY, negatifte NaN.

**Parametreler**

- **n** (`double`): sayı

### log2

```saqut signature
double log2(n : double)
```

2 tabanında logaritma; 0 için -INFINITY, negatifte NaN.

**Parametreler**

- **n** (`double`): sayı

### log10

```saqut signature
double log10(n : double)
```

10 tabanında logaritma; 0 için -INFINITY, negatifte NaN.

**Parametreler**

- **n** (`double`): sayı

### log1p

```saqut signature
double log1p(n : double)
```

`log(1 + n)`; `n` sıfıra yakınken de hassas.

**Parametreler**

- **n** (`double`): sayı

### expm1

```saqut signature
double expm1(n : double)
```

`exp(n) - 1`; `n` sıfıra yakınken de hassas.

**Parametreler**

- **n** (`double`): sayı

### cbrt

```saqut signature
double cbrt(n : double)
```

Küpkök; negatif sayıda da.

**Parametreler**

- **n** (`double`): sayı

### hypot

```saqut signature
double hypot(a : double, b : double)
```

Arada taşma olmadan `sqrt(a*a + b*b)`.

**Parametreler**

- **a** (`double`): bir kenar
- **b** (`double`): öteki kenar

### trunc

```saqut signature
double trunc(n : double)
```

Tam kısım: kesir atılır.

**Parametreler**

- **n** (`double`): sayı

### fract

```saqut signature
double fract(n : double)
```

Kesir kısmı, `n`'nin işaretiyle; `fract(-1.25)` -0.25'tir.

**Parametreler**

- **n** (`double`): sayı

### sign

```saqut signature
int sign(n : int)
long sign(n : long)
double sign(n : double)
decimal sign(n : decimal)
```

Negatif, sıfır, pozitif için -1, 0, 1. `double` -1.0 ya da 1.0 verir; sıfır ve NaN aynen döner.

**Parametreler**

- **n** (`int` ya da `long` ya da `double` ya da `decimal`): sayı

### mod

```saqut signature
int mod(a : int, b : int)
long mod(a : long, b : long)
double mod(a : double, b : double)
```

Aşağı yuvarlanan bölmenin kalanı; işareti `b`'ninkidir: `mod(-7, 3)` 2'dir, `-7 % 3` ise -1.

**Parametreler**

- **a** (`int` ya da `long` ya da `double`): bölünen
- **b** (`int` ya da `long` ya da `double`): bölen

**Hatalar**: Sıfır bölen `int` ve `long`'da panik verir; `double` NaN verir.

### clamp

```saqut signature
int clamp(
    value : int,
    low : int,
    high : int
)
long clamp(
    value : long,
    low : long,
    high : long
)
double clamp(
    value : double,
    low : double,
    high : double
)
decimal clamp(
    value : decimal,
    low : decimal,
    high : decimal
)
```

`value`'yu `low` ile `high` arasında tutar. NaN, NaN kalır.

**Parametreler**

- **value** (`int` ya da `long` ya da `double` ya da `decimal`): sayı
- **low** (`int` ya da `long` ya da `double` ya da `decimal`): alt sınır
- **high** (`int` ya da `long` ya da `double` ya da `decimal`): üst sınır

**Hatalar**: `low`, `high`'dan büyükse panik verir.

### lerp

```saqut signature
double lerp(
    a : double,
    b : double,
    t : double
)
```

`a` ile `b` arasındaki nokta: `t` 0 iken `a`, 1 iken `b`. `t` sınırlanmaz.

**Parametreler**

- **a** (`double`): başlangıç
- **b** (`double`): bitiş
- **t** (`double`): ne kadar yol

### toRadians

```saqut signature
double toRadians(degrees : double)
```

Dereceyi radyana çevirir.

**Parametreler**

- **degrees** (`double`): derece cinsinden açı

### toDegrees

```saqut signature
double toDegrees(radians : double)
```

Radyanı dereceye çevirir.

**Parametreler**

- **radians** (`double`): radyan cinsinden açı

### isNaN

```saqut signature
bool isNaN(n : double)
```

`n`'nin NaN ("sayı değil") olup olmadığını söyler; `==` bunu bulamaz.

**Parametreler**

- **n** (`double`): sayı

### isInfinite

```saqut signature
bool isInfinite(n : double)
```

`n`'nin `INFINITY` ya da `-INFINITY` olup olmadığını söyler.

**Parametreler**

- **n** (`double`): sayı

### isFinite

```saqut signature
bool isFinite(n : double)
```

`n`'nin ne sonsuz ne NaN olduğunu söyler.

**Parametreler**

- **n** (`double`): sayı

### INFINITY

```saqut signature
const INFINITY : double = 1.0 / 0.0
```

Her sayıdan büyük.

### NAN

```saqut signature
const NAN : double = 0.0 / 0.0
```

"Sayı değil"; kendisi dahil hiçbir şeye eşit değil.

### INT_MIN

```saqut signature
const INT_MIN : int = -2147483648
```

En küçük `int`.

### INT_MAX

```saqut signature
const INT_MAX : int = 2147483647
```

En büyük `int`.

### LONG_MIN

```saqut signature
const LONG_MIN : long = -9223372036854775808
```

En küçük `long`.

### LONG_MAX

```saqut signature
const LONG_MAX : long = 9223372036854775807
```

En büyük `long`.

### DOUBLE_MAX

```saqut signature
const DOUBLE_MAX : double =
    1.7976931348623157e308
```

En büyük sonlu `double`.

### DOUBLE_EPSILON

```saqut signature
const DOUBLE_EPSILON : double =
    2.220446049250313e-16
```

1.0 ile bir sonraki `double` arasındaki fark.

### gcd

```saqut signature
int gcd(a : int, b : int)
long gcd(a : long, b : long)
```

En büyük ortak bölen; negatif olmaz, `gcd(0, 0)` 0'dır.

**Parametreler**

- **a** (`int` ya da `long`): birinci sayı
- **b** (`int` ya da `long`): ikinci sayı

### lcm

```saqut signature
int lcm(a : int, b : int)
long lcm(a : long, b : long)
```

En küçük ortak kat; negatif olmaz, biri 0 ise 0. Sığmayan sonuç `--debug` ile panik verir, yoksa başa sarar.

**Parametreler**

- **a** (`int` ya da `long`): birinci sayı
- **b** (`int` ya da `long`): ikinci sayı

### countOnes

```saqut signature
int countOnes(value : uint)
int countOnes(value : ulong)
```

Kaç bitin 1 olduğu.

**Parametreler**

- **value** (`uint` ya da `ulong`): sayı

### leadingZeros

```saqut signature
int leadingZeros(value : uint)
int leadingZeros(value : ulong)
```

En yüksek 1'in üstündeki 0 bit sayısı; 0 için tipin genişliği.

**Parametreler**

- **value** (`uint` ya da `ulong`): sayı

### trailingZeros

```saqut signature
int trailingZeros(value : uint)
int trailingZeros(value : ulong)
```

En düşük 1'in altındaki 0 bit sayısı; 0 için tipin genişliği.

**Parametreler**

- **value** (`uint` ya da `ulong`): sayı

### rotateLeft

```saqut signature
uint rotateLeft(value : uint, count : int)
ulong rotateLeft(value : ulong, count : int)
```

Bitleri yukarı kaydırır; taşanlar alttan geri girer.

**Parametreler**

- **value** (`uint` ya da `ulong`): bitler
- **count** (`int`): kaç basamak; negatif ters yöne döndürür

### rotateRight

```saqut signature
uint rotateRight(value : uint, count : int)
ulong rotateRight(
    value : ulong,
    count : int
)
```

Bitleri aşağı kaydırır; taşanlar üstten geri girer.

**Parametreler**

- **value** (`uint` ya da `ulong`): bitler
- **count** (`int`): kaç basamak; negatif ters yöne döndürür

### bitsOf

```saqut signature
ulong bitsOf(value : double)
```

Bir `double`'ın 64 biti, `ulong` olarak.

**Parametreler**

- **value** (`double`): sayı

### fromBits

```saqut signature
double fromBits(bits : ulong)
```

Bu bitlere sahip `double`.

**Parametreler**

- **bits** (`ulong`): bitler

## İlk örnek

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
