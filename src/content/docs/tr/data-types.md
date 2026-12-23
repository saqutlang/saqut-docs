---
title: "Veri Tipleri"
description: "Tip, bir adın ne tür bir değer tuttuğunu ve onunla neler yapılabileceğini söyler."
---

**Tip**, bir adın ne tür bir değer tuttuğunu ve o değerle hangi işlemlerin yapılabileceğini söyler. İki sayıyı toplayabilirsiniz; bir şehir adını ikiye bölemezsiniz. Derleyici bunu program çalışmadan denetler.

```saqut title="first.sqt"
int main() {
    let age : int = 30;
    let temperature : double = 21.5;
    let raining : bool = false;
    let city : string = "Izmir";

    print(age);
    print(temperature.toString());
    print(raining.toString());
    print(city);
    return 0;
}
```

```text output
30
21.5
false
Izmir
```

`print` bir `string` ya da `int` alır. Diğer tiplerde `.toString()` değeri metne çevirir.

## Temel tipler

| Tip | Tuttuğu | Örnek |
|---|---|---|
| `int` | tam sayı | `-3`, `0`, `42` |
| `uint`, `long`, `ulong`, `byte` | farklı aralıklı tam sayılar | bkz. [sayı tipleri](/tr/numbers/) |
| `double` | ondalıklı sayı, yaklaşık | `21.5` |
| [`decimal`](/tr/decimal/) | ondalıklı sayı, tam; para için | `19.90` |
| `bool` | `true` ya da `false` | `true` |
| `string` | metin | `"Izmir"` |

Tek karakter için ayrı bir tip yoktur: bir harf, uzunluğu 1 olan bir `string`'dir.

İleriki sayfalarda bunlardan kurulan tipler gelir: [diziler](/tr/arrays/), [struct'lar](/tr/structs/), [enum'lar](/tr/enums/) ve [sınıflar](/tr/classes/).

## Tipi yazmamak

Bu sayfadaki örnekler tipi görebilesiniz diye hep yazar. İlk değer tipi aynı satırda gösteriyorsa yazmayabilirsiniz: `let age = 30;` bir `int`, `let city = "Izmir";` bir `string` olur. `uint`, `long`, `ulong`, `byte` ve `decimal` ise yazılmak zorundadır. Kuralın tamamı [değişkenler](/tr/variables/) sayfasında.

## Sık yapılan yanlış

Bir değerin tipi kendiliğinden değişmez; tam sayı bile kendiliğinden ondalıklı olmaz:

```saqut title="mix.sqt"
int main() {
    let age : int = 30;
    let height : double = 1.75;
    let sum : double = age + height;
    return 0;
}
```

```text error
mix.sqt:4:24: error: operator `+` needs operands of the same type, found int and double [TypeMismatch]
hint: convert one side explicitly with `as`
```

Çözüm, dönüşümü açıkça yazmaktır: `(age as double) + height`. Bkz. [tip dönüşümü](/tr/type-casting/).

## Alıştırma

Bir kitabı dört değişkenle anlatın: adı, sayfa sayısı, fiyatı ve satılıp satılmadığı. Dördünü de yazdırın.

<details>
<summary>Yanıt</summary>

```saqut title="ans.sqt"
int main() {
    let name : string = "Ada";
    let pages : int = 320;
    let price : double = 12.5;
    let sold : bool = true;
    print(name);
    print(pages);
    print(price.toString());
    print(sold.toString());
    return 0;
}
```

```text output
Ada
320
12.5
true
```

</details>

Sırada: [sayı tipleri](/tr/numbers/).
