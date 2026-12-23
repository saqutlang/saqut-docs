---
title: "if ve else"
description: "if, bir bloğu yalnız koşul doğruysa çalıştırır."
---

`if`, bir komut bloğunu yalnız bir koşul doğruysa çalıştırır.

```saqut title="first.sqt"
int main() {
    let temperature : int = 31;
    if (temperature > 30) {
        print("It is hot");
    }
    print("Done");
    return 0;
}
```

```text output
It is hot
Done
```

## Satır satır

- `if (temperature > 30)`: **koşul** parantez içindedir ve bir [`bool`](/tr/bool/) değeridir.
- `{` ile `}` arasındaki **blok** koşul `true` ise çalışır, değilse atlanır.
- `print("Done")` bloğun dışındadır, her zaman çalışır.

## else

`else`, "değilse" demektir. `else if` ile birden çok koşul yukarıdan aşağıya denenir; yalnız ilk doğru olan çalışır.

```saqut title="chain.sqt"
int main() {
    let score : int = 72;
    if (score >= 85) {
        print("excellent");
    } else if (score >= 50) {
        print("passed");
    } else {
        print("failed");
    }
    return 0;
}
```

```text output
passed
```

Blok içinde tanımlanan değişken yalnız o bloğun `}` işaretine kadar yaşar.

## Değer veren if

`if` bir değer de üretebilir. Her dalın hangi değeri vereceğini `yield` söyler ve komut `;` ile biter.

```saqut title="value.sqt"
int main() {
    let price : int = 200;
    let member : bool = true;
    let discount : int = if (member) {
        yield price / 10;
    } else {
        yield 0;
    };
    print(price - discount);
    return 0;
}
```

```text output
180
```

`else` varsa sonuç, verilen değerlerin tipindedir. `else` yoksa sonuç boş kalabilir: bkz. [yield](/tr/yield/).

## Sık yapılan yanlışlar

Parantez zorunludur:

```saqut title="noparen.sqt"
int main() {
    let x : int = 3;
    if x > 1 {
        print("yes");
    }
    return 0;
}
```

```text error
noparen.sqt:3:8: error: `(` expected (`if (condition)` parentheses), found: `x` [ExpectedToken]
```

Sayı koşul olmaz. `count > 0` yazın:

```saqut title="notbool.sqt"
int main() {
    let count : int = 1;
    if (count) {
        print("some");
    }
    return 0;
}
```

```text error
notbool.sqt:3:9: error: a condition must be bool, found int [ConditionNotBool]
hint: write the comparison explicitly, for example `x != 0`
```

## Alıştırma

Bir sayının pozitif mi, negatif mi, sıfır mı olduğunu yazdırın.

<details>
<summary>Yanıt</summary>

```saqut title="ans.sqt"
int main() {
    let number : int = -4;
    if (number > 0) {
        print("positive");
    } else if (number < 0) {
        print("negative");
    } else {
        print("zero");
    }
    return 0;
}
```

```text output
negative
```

</details>

Sırada: [koşullar](/tr/conditions/).
