---
title: "Fonksiyonlar"
description: "Fonksiyon, değer alıp sonuç döndüren, adı olan bir komut bloğudur."
---

**Fonksiyon**, bir komut bloğuna ad verir; böylece o bloğu birçok yerden çalıştırabilirsiniz.

```saqut title="first.sqt"
int square(x : int) {
    return x * x;
}

int main() {
    print(square(4));
    print(square(7));
    return 0;
}
```

```text output
16
49
```

## Satır satır

`int square(x : int)` şöyle okunur: `square` adlı fonksiyon, `x` adında bir `int` alır, bir `int` döndürür.

- `x` bir **parametredir**: fonksiyonun içindeki ad.
- `square(4)` bir **çağrıdır**; `4`, `x`'e verilen **argümandır**.
- `return` fonksiyonu bitirir ve sonucu çağırana verir.

Bir şey döndürmeyen fonksiyonun tipi `void`'dir. Fonksiyonlar dosyanın en üst düzeyine yazılır, birbirinin içine yazılmaz; sıraları önemli değildir.

## Örnekler

```saqut title="more.sqt"
void line(symbol : string, count : int) {
    let text : string = "";
    for (let i : int = 0; i < count; i += 1) {
        text += symbol;
    }
    print(text);
}

int max3(a : int, b : int, c : int) {
    if (a >= b && a >= c) {
        return a;
    }
    if (b >= c) {
        return b;
    }
    return c;
}

int main() {
    line("-", 10);
    print(max3(4, 9, 2));
    line("=", 10);
    return 0;
}
```

```text output
----------
9
==========
```

## Parametreyi değiştirmek

Parametreye atama yapmak yalnız fonksiyonun kendi adını değiştirir:

```saqut title="copy.sqt"
void change(n : int) {
    n = 100;
}

int main() {
    let x : int = 1;
    change(x);
    print(x);
    return 0;
}
```

```text output
1
```

Diziler, struct'lar ve sınıf nesneleri paylaşılır; bu yüzden **içlerinde** yapılan değişiklik çağırana da görünür, bkz. [diziler](/tr/arrays/).

## Aynı ad, farklı parametreler

```saqut title="overload.sqt"
string describe(n : int) {
    return "number " + n.toString();
}

string describe(s : string) {
    return "text " + s;
}

int main() {
    print(describe(5));
    print(describe("five"));
    return 0;
}
```

```text output
number 5
text five
```

Derleyici parametre tipleri tam uyan fonksiyonu seçer.

## İstenen sayıda argüman

`...ad : T[]` biçiminde yazılan son parametre, argümanları bir dizide toplar. Hazır bir dizi, önüne `...` konarak verilir.

```saqut title="variadic.sqt"
int sum(...numbers : int[]) {
    let total : int = 0;
    for (const n : int in numbers) {
        total += n;
    }
    return total;
}

int main() {
    print(sum());
    print(sum(1, 2, 3));
    let ready : int[] = [4, 5];
    print(sum(...ready));
    return 0;
}
```

```text output
0
6
9
```

## Sık yapılan yanlışlar

```saqut title="count.sqt"
int add(a : int, b : int) {
    return a + b;
}

int main() {
    print(add(1));
    return 0;
}
```

```text error
count.sqt:6:11: error: function `add` takes 2 argument(s), found 1 [WrongArgumentCount]
```

Sonuç döndüren bir fonksiyonun her yolu `return` ile bitmelidir:

```saqut title="noreturn.sqt"
int sign(n : int) {
    if (n > 0) {
        return 1;
    }
}

int main() {
    return 0;
}
```

```text error
noreturn.sqt:1:1: error: function `sign` must return a value of type int on every path [MissingReturn]
hint: add a `return` at the end of the function
```

## Alıştırma

Bir sayının çift olup olmadığını söyleyen `isEven` fonksiyonunu yazın.

<details>
<summary>Yanıt</summary>

```saqut title="ans.sqt"
bool isEven(n : int) {
    return n % 2 == 0;
}

int main() {
    print(isEven(8).toString());
    print(isEven(9).toString());
    return 0;
}
```

```text output
true
false
```

</details>

Sırada: [diziler](/tr/arrays/).
