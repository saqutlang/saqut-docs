---
title: "Sayı Tipleri"
description: "saQut'ta beş tam sayı tipi, küsuratlı sayılar için de double ve decimal vardır."
---

saQut'ta birden çok sayı tipi vardır. Bunlar **boyutlarıyla**, yani bir değerin bellekte kapladığı yerle ayrılır; boyut da tutulabilecek en küçük ve en büyük değeri belirler.

```saqut title="first.sqt"
int main() {
    let people : int = 1200;
    let worldPeople : long = 8000000000;
    let pixel : byte = 255;
    let ratio : double = 0.75;

    print(people);
    print(worldPeople.toString());
    print(pixel.toString());
    print(ratio.toString());
    return 0;
}
```

```text output
1200
8000000000
255
0.75
```

## Tipler

**Bit**, 0 ya da 1'dir. Bit sayısı arttıkça aralık genişler. **İşaretli** tip negatif sayı tutabilir; **işaretsiz** tip tutamaz.

| Tip | Bit | İşaretli | En küçük | En büyük | Ne zaman seçilir |
|---|---:|---|---:|---:|---|
| `int` | 32 | evet | -2147483648 | 2147483647 | saymak; ilk seçiminiz bu olsun |
| `uint` | 32 | hayır | 0 | 4294967295 | değer negatif olamıyor ve 2 milyarı geçebiliyorsa ya da bit desenleriyle çalışıyorsanız |
| `long` | 64 | evet | -9223372036854775808 | 9223372036854775807 | `int` yetmiyorsa: büyük toplamlar, milisaniyeler, dosya boyutları |
| `ulong` | 64 | hayır | 0 | 18446744073709551615 | negatif olamayan büyük değerler, örneğin özet (hash) değerleri |
| `byte` | 8 | hayır | 0 | 255 | ham veri: bir dosyanın tek baytı, bir renk kanalı |
| `double` | 64 | evet | | | ölçümler gibi küsuratlı sayılar |
| [`decimal`](/tr/decimal/) | 128 | evet | yaklaşık -1,7 × 10^20 | yaklaşık 1,7 × 10^20 | para: küsuratın tam olması gerekiyorsa |

Sınırları dile sorabilirsiniz:

```saqut title="limits.sqt"
int main() {
    print(int.min);
    print(int.max);
    print(uint.max.toString());
    print(long.min.toString());
    print(long.max.toString());
    print(ulong.max.toString());
    print(byte.max.toString());
    return 0;
}
```

```text output
-2147483648
2147483647
4294967295
-9223372036854775808
9223372036854775807
18446744073709551615
255
```

`uint` sizi negatif sayılara karşı korumaz: sıfırın altına inen bir çıkarma programı durdurmaz, çok büyük bir sayıya döner.

## Sonuç sığmazsa ne olur

Aralığının sonunu geçen tam sayı **başa sarar**: öteki uçtan devam eder. Program durmaz.

```saqut title="wrap.sqt"
int main() {
    let a : int = 2147483647;
    a += 1;
    print(a);

    let small : byte = 250;
    small += 10;
    print(small.toString());

    let u : uint = 0;
    u -= 1;
    print(u.toString());
    return 0;
}
```

```text output
-2147483648
4
4294967295
```

Beklediğiniz değerlerden açıkça daha geniş bir tip seçin. Koda doğrudan yazılan bir değeri ise derleyici denetler:

```saqut title="toobig.sqt"
int main() {
    let pixel : byte = 300;
    return 0;
}
```

```text error
toobig.sqt:2:24: error: the literal 300 does not fit byte [LiteralOutOfRange]
hint: use a wider type or `as`
```

## Yazılan sayının tipi nedir?

Sayı tipini yazıldığı yerden alır: `let x : long = 5;` satırındaki `5` bir `long`'dur. Belirleyen bir şey yoksa tam sayı `int`, noktalı sayı `double` olur. Yani `let x = 5;` bir `int`'tir; `long` için tipi yazarsınız. Sayı on altılık tabanda da yazılabilir, örneğin `0xff`.

## Farklı sayı tipleri karışmaz

```saqut title="mixsign.sqt"
int main() {
    let a : int = 5;
    let b : uint = 5;
    print(a + b);
    return 0;
}
```

```text error
mixsign.sqt:4:11: error: operator `+` needs operands of the same type, found int and uint [TypeMismatch]
hint: convert one side explicitly with `as`
```

Bir tarafı [`as`](/tr/type-casting/) ile dönüştürün.

## `double` yaklaşık değer tutar

`double`, ondalıklı sayıların çoğunu yalnız yaklaşık olarak saklar:

```saqut title="dbl.sqt"
int main() {
    let a : double = 0.1;
    let b : double = 0.2;
    print((a + b).toString());
    print((1.0 / 0.0).toString());
    return 0;
}
```

```text output
0.30000000000000004
inf
```

Para tutarlarını `double` ile eşitlik için karşılaştırmayın; en küçük birimi (kuruşu) `int` ya da `long` ile sayın ya da [`decimal`](/tr/decimal/) kullanın. `double` bir sayıyı sıfıra bölmek `inf` (sonsuz) verir. Tam sayıyı sıfıra bölmek ise programı **panic** ile, yani devam edilemeyen bir hatayla durdurur:

```saqut title="div0.sqt"
int main() {
    let people : int = 0;
    print(100 / people);
    return 0;
}
```

```text panic
panic: division by zero or INT_MIN / -1 at div0.sqt:3:11
```

## Metinden sayı okumak

```saqut title="parse.sqt"
int main() {
    let text : string = "4294967295";
    let count : uint = text as uint;
    print(count.toString());
    return 0;
}
```

```text output
4294967295
```

Metin bir sayı değilse `as` panic verir. Bunun yerine hata değeri döndüren biçim [Hatalar](/tr/errors/) sayfasında.

## Alıştırma

36500 günde kaç saniye vardır? Yanıt bir `int`'e sığmaz.

<details>
<summary>Yanıt</summary>

```saqut title="ans.sqt"
int main() {
    const secondsPerDay : long = 86400;
    let days : long = 36500;
    print((days * secondsPerDay).toString());
    return 0;
}
```

```text output
3153600000
```

</details>

Sırada: [bool](/tr/bool/).
