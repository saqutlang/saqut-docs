---
title: "Koşullar"
description: "Koşulları &&, || ve ! ile birleştirin."
---

Üç operatör birkaç koşuldan tek bir koşul kurar.

```saqut title="first.sqt"
int main() {
    let age : int = 25;
    let hasTicket : bool = true;
    if (age >= 18 && hasTicket) {
        print("come in");
    }
    return 0;
}
```

```text output
come in
```

| Operatör | Okunuşu | Ne zaman doğru |
|---|---|---|
| `a && b` | ve | ikisi de doğruysa |
| `a \|\| b` | ya da | en az biri doğruysa |
| `!a` | değil | `a` yanlışsa |

## Bir örnek

```saqut title="all.sqt"
int main() {
    let day : int = 6;
    let holiday : bool = false;

    let weekend : bool = day == 6 || day == 7;
    let working : bool = !(weekend || holiday);

    print(weekend.toString());
    print(working.toString());
    return 0;
}
```

```text output
true
false
```

## Sağ taraf çalışmayabilir

`&&` sol taraf yanlışsa, `||` sol taraf doğruysa orada durur. Buna **kısa devre** denir. Böylece sol taraf sağ tarafı koruyabilir:

```saqut title="short.sqt"
int main() {
    let people : int = 0;
    let cake : int = 12;
    if (people != 0 && cake / people >= 2) {
        print("two slices each");
    } else {
        print("cannot share");
    }
    return 0;
}
```

```text output
cannot share
```

`people` 0 ise bölme hiç yapılmaz. Sıra tersine olsaydı program panic ile dururdu.

## ve ile ya da'yı birlikte kullanmak

`&&`, `||`'den önce uygulanır. Okuyanın bunu hatırlaması gerekmesin diye parantez yazın:

```saqut title="leap.sqt"
int main() {
    let year : int = 2000;
    let leap : bool = year % 4 == 0 && (year % 100 != 0 || year % 400 == 0);
    if (leap) {
        print("leap year");
    }
    return 0;
}
```

```text output
leap year
```

## Sık yapılan yanlış

İki taraf da `bool` olmalıdır:

```saqut title="mixint.sqt"
int main() {
    let a : int = 1;
    if (a && a > 0) {
        print("x");
    }
    return 0;
}
```

```text error
mixint.sqt:3:9: error: operator `&&` needs operands of the same type, found int and bool [TypeMismatch]
hint: convert one side explicitly with `as`
```

## Alıştırma

Bir sayı hem 3'e hem 5'e bölünüyorsa bir ileti yazdırın.

<details>
<summary>Yanıt</summary>

```saqut title="ans.sqt"
int main() {
    let number : int = 30;
    if (number % 3 == 0 && number % 5 == 0) {
        print("divisible by both");
    }
    return 0;
}
```

```text output
divisible by both
```

</details>

Sırada: [switch](/tr/switch/).
