---
title: "yield"
description: "yield, değer olarak kullanılan if, switch ya da döngüden değer verir."
---

`if`, `switch`, `while` ve `for` değer beklenen yerde de kullanılabilir. `yield` onlardan dışarı değer verir.

```saqut title="first.sqt"
int main() {
    let n : int = 7;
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

`yield` fonksiyondan çıkmaz; çıkan `return`'dür.

## Liste kuran döngü

Döngüde her `yield` bir eleman ekler. Sonuç bir [dizidir](/tr/arrays/).

```saqut title="loop.sqt"
int main() {
    let squares : int[] = for (let i : int = 1; i <= 5; i += 1) {
        yield i * i;
    };
    print(squares.toString());
    return 0;
}
```

```text output
[1, 4, 9, 16, 25]
```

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
    let age : int = 12;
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
hint: convert explicitly with `as`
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
