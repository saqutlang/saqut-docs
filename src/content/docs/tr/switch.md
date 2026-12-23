---
title: "switch"
description: "switch bir değeri birkaç olasılıkla karşılaştırıp bir dal seçer."
---

`switch` bir değeri birkaç olasılıkla karşılaştırır ve eşleşen dalı çalıştırır.

```saqut title="first.sqt"
int main() {
    let day : int = 3;
    switch (day) {
        case 1:
            print("Monday");
        case 2:
            print("Tuesday");
        case 3:
            print("Wednesday");
        default:
            print("another day");
    }
    return 0;
}
```

```text output
Wednesday
```

## Satır satır

- `switch (day)` incelenen değerdir.
- `case 3:` `day` 3'e eşitse çalışır. Yalnız o dal çalışır; `break` yazmanız gerekmez, sonraki dala geçilmez.
- `default:` hiçbiri eşleşmezse çalışır.

## Tek dalda birden çok değer

Değerleri virgülle ayırın. `switch` tam sayılarla, metinle ve [enum'larla](/tr/enums/) çalışır.

```saqut title="several.sqt"
int main() {
    let month : string = "July";
    switch (month) {
        case "December", "January", "February":
            print("winter");
        case "June", "July", "August":
            print("summer");
        default:
            print("spring or autumn");
    }
    return 0;
}
```

```text output
summer
```

## Değer veren switch

```saqut title="value.sqt"
int main() {
    let size : string = "M";
    let price : int = switch (size) {
        case "S": yield 80;
        case "M": yield 90;
        default: yield 100;
    };
    print(price);
    return 0;
}
```

```text output
90
```

`default` yoksa sonuç boş kalabilir (bkz. [opt](/tr/optional/)); bütün değerleri yazılmış bir enum bunun dışındadır.

## Sık yapılan yanlışlar

Aynı değerin iki kez yazılması:

```saqut title="dup.sqt"
int main() {
    let day : int = 1;
    switch (day) {
        case 1:
            print("a");
        case 1:
            print("b");
    }
    return 0;
}
```

```text error
dup.sqt:6:14: error: this case value is handled twice [DuplicateDeclaration]
```

Başka tipte bir case:

```saqut title="wrongtype.sqt"
int main() {
    let day : int = 1;
    switch (day) {
        case "1":
            print("a");
    }
    return 0;
}
```

```text error
wrongtype.sqt:4:14: error: a case value must be int, found string [TypeMismatch]
```

## Alıştırma

Metin olarak verilen işlemi (`+`, `-` ya da `*`) 6 ve 7 sayılarına uygulayın.

<details>
<summary>Yanıt</summary>

```saqut title="ans.sqt"
int main() {
    let op : string = "*";
    let result : int = switch (op) {
        case "+": yield 6 + 7;
        case "-": yield 6 - 7;
        case "*": yield 6 * 7;
        default: yield 0;
    };
    print(result);
    return 0;
}
```

```text output
42
```

</details>

Sırada: [while döngüsü](/tr/while-loop/).
