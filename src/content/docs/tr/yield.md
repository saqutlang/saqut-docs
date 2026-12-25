---
title: "yield"
description: "yield, bir değişkeni if, switch ya da döngüden doldurmanın kısa yoludur."
---

`yield` bilmeden de her saQut programını yazabilirsiniz. Yalnız sık yazılan iki kodu kısaltır: bir değer seçmeyi ve bir liste kurmayı. Bu sayfa bugün zor gelirse atlayın, sonra dönersiniz.

## Bir değer seçmek

Bildiğiniz yol budur. Bir değişken açılır, `if` içinde doldurulur:

```saqut title="long.sqt"
int main() {
    let n = 7;
    let kind : string = "";
    if (n % 2 == 0) {
        kind = "even";
    } else {
        kind = "odd";
    }
    print(kind);
    return 0;
}
```

```text output
odd
```

Değişken önce, kimsenin istemediği boş bir metin tutar. `yield` ile değeri `if`'in kendisi verir:

```saqut title="short.sqt"
int main() {
    let n = 7;
    let kind : string = if (n % 2 == 0) {
        yield "even";
    } else {
        yield "odd";
    };
    print(kind);
    return 0;
}
```

```text output
odd
```

`yield "odd";` satırını "değer `"odd"` olsun" diye okuyun. Üç şey değişti:

- `let kind : string =`, `if`'in önüne geldi.
- `kind = ` yazan yerde `yield` var.
- Son `}` işaretinden sonra `;` var, çünkü hepsi tek bir `let` satırıdır.

`switch` de aynı biçimde çalışır:

```saqut title="switch.sqt"
int main() {
    let day = 6;
    let name : string = switch (day) {
        case 6: yield "Saturday";
        case 7: yield "Sunday";
        default: yield "weekday";
    };
    print(name);
    return 0;
}
```

```text output
Saturday
```

## Bir liste kurmak

Bildiğiniz yol: boş bir [dizi](/tr/arrays/) açılır, döngüde `push` ile doldurulur.

```saqut title="longlist.sqt"
int main() {
    let squares : int[] = [];
    for (let i = 1; i <= 5; i += 1) {
        squares.push(i * i);
    }
    print(squares.toString());
    return 0;
}
```

```text output
[1, 4, 9, 16, 25]
```

`yield` ile listeyi döngünün kendisi verir:

```saqut title="shortlist.sqt"
int main() {
    let squares : int[] = for (let i = 1; i <= 5; i += 1) {
        yield i * i;
    };
    print(squares.toString());
    return 0;
}
```

```text output
[1, 4, 9, 16, 25]
```

## Tek sözcük, iki iş

| Nerede | `yield x;` ne yapar | Elinize ne geçer |
|---|---|---|
| `if`, `switch`, [`catch`](/tr/errors/) | değeri verir ve bloğu **bitirir** | tek değer |
| `for`, `while` | bir eleman ekler, döngü **devam eder** | dizi |

Peki `return`? O, fonksiyonun tamamını bitirir. `yield` fonksiyondan hiç çıkmaz.

## Bazı elemanları almamak

`yield` olmayan tur bir şey eklemez; böylece döngüyle eleme yapılır:

```saqut title="filter.sqt"
int main() {
    let words : string[] = ["sun", "", "moon", ""];
    let filled : string[] = for (const w : string in words) {
        if (w != "") {
            yield w;
        }
    };
    print(filled.toString());
    return 0;
}
```

```text output
["sun", "moon"]
```

`break` toplamayı bitirir. Hiç `yield` etmeyen döngü boş dizi verir.

## else olmadan

`else` olmayan bir `if` değersiz kalabilir, bu yüzden tipi [`opt<T>`](/tr/optional/) yani "bir değer ya da hiç"tir. `??` değer yoksa kullanılacak olanı verir.

```saqut title="noelse.sqt"
int main() {
    let age = 12;
    let ticket : opt<int> = if (age >= 18) {
        yield 100;
    };
    print(ticket ?? 0);
    return 0;
}
```

```text output
0
```

## Sık yapılan yanlışlar

`else` olmayan `if`'ten düz bir değer beklemek:

```saqut title="missing.sqt"
int main() {
    let n : int = 1;
    let label : string = if (n > 0) {
        yield "positive";
    };
    return 0;
}
```

```text error
missing.sqt:3:26: error: cannot initialize string variable `label` with opt<string> [TypeMismatch]
hint: it may be `null`: take the value out with `x else { ... }`, or give another one with `x ?? other`
```

Dalların farklı tipte değer vermesi:

```saqut title="mixed.sqt"
int main() {
    let n : int = 1;
    let label : string = if (n > 0) {
        yield "positive";
    } else {
        yield 0;
    };
    return 0;
}
```

```text error
mixed.sqt:6:9: error: the branches give different types: string and int [TypeMismatch]
```

## Alıştırma

`[1, 2, 3, 4, 5, 6]` içindeki çift sayıların iki katından bir liste yapın.

<details>
<summary>Yanıt</summary>

```saqut title="ans.sqt"
int main() {
    let numbers : int[] = [1, 2, 3, 4, 5, 6];
    let doubledEven : int[] = for (const n : int in numbers) {
        if (n % 2 == 0) {
            yield n * 2;
        }
    };
    print(doubledEven.toString());
    return 0;
}
```

```text output
[4, 8, 12]
```

</details>

Sırada: [fonksiyonlar](/tr/functions/).
