---
title: "Tip Dönüşümü"
description: "as operatörü bir değeri başka bir tipe çevirir; yalnız sizin yazdığınız yerde."
---

`as`, bir değerden başka tipte bir değer üretir. saQut yalnız `as` yazdığınız yerde dönüştürme yapar.

```saqut title="first.sqt"
int main() {
    let total : int = 7;
    let count : int = 2;
    let average : double = (total as double) / (count as double);
    print(average.toString());
    return 0;
}
```

```text output
3.5
```

## Satır satır

`total as double`, 7 sayısının `double` halidir. `total` değişmez. Dönüşüm olmasaydı `7 / 2` sonucu `3` olurdu.

## Sayılar arasında

`int`'ten `long`'a gibi daha geniş bir tipe geçiş değeri korur. Daha dar bir tipe geçiş değeri uyarı vermeden ve programı durdurmadan değiştirebilir:

```saqut title="narrow.sqt"
int main() {
    let big : int = 300;
    print((big as byte).toString());
    let negative : int = -1;
    print((negative as uint).toString());
    let price : double = -7.9;
    print(price as int);
    return 0;
}
```

```text output
44
4294967295
-7
```

- Sığmayan tam sayının yalnız en alt bitleri kalır.
- `double`'dan tam sayıya geçerken küsurat atılır. Aralık dışındaki değer en yakın sınıra oturur.

## Nasıl dönüştürüleceğini söylemek

`<` ile `>` arasına yazılan sözcük kuralı seçer:

```saqut title="modes.sqt"
int main() {
    let big : int = 300;
    print((big as<clamp> byte).toString());
    print((big as<wrap> byte).toString());
    let x : double = 2.5;
    print(x as<truncate> int);
    print(x as<round> int);
    print(x as<floor> int);
    print(x as<ceil> int);
    return 0;
}
```

```text output
255
44
2
3
2
3
```

| Biçim | Kural |
|---|---|
| `as<clamp>` | en yakın sınırda dur |
| `as<wrap>` | en alt bitleri al |
| `as<truncate>` | küsuratı at |
| `as<round>` | en yakın tam sayı; .5 sıfırdan uzağa gider |
| `as<floor>` | bir alttaki tam sayı |
| `as<ceil>` | bir üstteki tam sayı |

## decimal

[`decimal`](/tr/decimal/) diğer sayı tiplerine ve onlardan yalnız `as` ile dönüşür:

```saqut title="dec.sqt"
int main() {
    let count : int = 3;
    let price : decimal = 19.90;
    let total : decimal = price * (count as decimal);
    print(total.toString());
    print(total as int);
    print(total as<round> int);
    return 0;
}
```

```text output
59.7
59
60
```

`decimal`'den tam sayıya geçerken küsurat atılır ve tipin sınırında durulur; `as<round>`, `as<floor>` ve `as<ceil>` de çalışır. `decimal`'den `byte`'a dönüşüm yoktur.

## Metin ve sayı

```saqut title="texts.sqt"
int main() {
    let port : int = "8080" as int;
    print(port + 1);
    print(255 as<hexadecimal> string);
    print(5 as<binary> string);
    print("ff" as<hexadecimal> int);
    return 0;
}
```

```text output
8081
ff
101
255
```

## Metin ve baytlar

`bytes as string` baytları UTF-8 metin sayar ve **denetlemez**: geçersiz baytlar string'in içine girer. Baytlar dışarıdan geliyorsa, örneğin bir dosyadan ya da başka bir programdan, [`utf8`](/tr/encoding/) modülünün denetleyen `decode` fonksiyonunu kullanın:

```saqut title="bytes.sqt"
import { decode } from "utf8";

int main() {
    let bytes : byte[] = [72, 105, 255];
    let unchecked : string = bytes as string;
    print(unchecked.byteLength);

    let checked : string = decode(bytes) catch e {
        print(e.message);
        yield "";
    };
    return 0;
}
```

```text output
3
invalid UTF-8 at byte 2
```

## bool'dan metne ve onaltılık

`as string` bir `bool` üzerinde de çalışır ve `true` ya da `false` verir. `as<hexadecimal>` bir tam sayıyı 16 tabanında yazar ya da okur; negatif sayıda saklandığı bitler görünür.

```saqut title="boolstr.sqt"
int main() {
    let ok : bool = 3 > 2;
    let text : string = "ok: " + (ok as string);
    print(text);
    print(255 as<hexadecimal> string);
    print("7f" as<hexadecimal> int);
    print(-1 as<hexadecimal> string);
    return 0;
}
```

```text output
ok: true
ff
127
ffffffff
```

## Sık yapılan yanlışlar

Tam olarak sayı olmayan metin panic verir. Boşluk ve `+` kabul edilmez:

```saqut title="bad.sqt"
int main() {
    let n : int = "12 apples" as int;
    return 0;
}
```

```text panic
panic: the text is not a valid number at bad.sqt:2:19
```

Her tip her tipe dönüştürülemez:

```saqut title="nobool.sqt"
int main() {
    let n : int = true as int;
    return 0;
}
```

```text error
nobool.sqt:2:19: error: cannot convert bool to int [InvalidCast]
```

## Alıştırma

Bir fiyat 19.75. Önce en yakın tam sayıya yuvarlayıp, sonra küsuratını atıp yazdırın.

<details>
<summary>Yanıt</summary>

```saqut title="ans.sqt"
int main() {
    let price : double = 19.75;
    print(price as<round> int);
    print(price as int);
    return 0;
}
```

```text output
20
19
```

</details>

Sırada: [if ve else](/tr/if-else/).
