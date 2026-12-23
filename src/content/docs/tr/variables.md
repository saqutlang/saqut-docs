---
title: "Değişkenler ve Sabitler"
description: "Değişken bir değer tutan adlı bir yerdir; sabit, değeri bir kez verilen addır."
---

**Değişken**, bir değere verilen addır. Böylece değeri sonra yine kullanabilir ve değiştirebilirsiniz.

```saqut title="first.sqt"
int main() {
    let score : int = 10;
    print(score);
    score = 25;
    print(score);
    return 0;
}
```

```text output
10
25
```

## Satır satır

`let score : int = 10;` dört parçadan oluşur:

| Parça | Anlamı |
|---|---|
| `let` | yeni bir değişken tanımlanıyor |
| `score` | değişkenin adı |
| `: int` | **tipi**, yani tuttuğu değerin türü; `int` tam sayıdır |
| `= 10` | ilk değeri |

`score = 25;` aynı değişkene yeni bir değer koyar. `=` işareti "eşittir" demek değildir; "sağdaki değeri soldaki ada koy" demektir.

## Sabitler

`const` ile tanımlanan ada başka bir değer verilemez. Önce `const` kullanın; değer değişmesi gerekiyorsa `let` yazın.

```saqut title="shop.sqt"
int main() {
    const price : int = 40;
    let count : int = 3;
    let total : int = price * count;
    print(total);

    total += 5;
    print(total);
    return 0;
}
```

```text output
120
125
```

`total += 5;`, `total = total + 5;` demenin kısa yoludur. `-=`, `*=`, `/=` ve `%=` de aynı biçimde çalışır. saQut'ta `++` ve `--` yoktur; `i += 1` yazılır.

Tek komutta birden çok ad tanımlanabilir:

```saqut title="blockscope.sqt"
int main() {
    let width : int = 4, height : int = 5;
    let area : int = width * height;
    print(area);
    return 0;
}
```

```text output
20
```

## Sık yapılan yanlışlar

Sabiti değiştirmeye çalışmak:

```saqut title="constw.sqt"
int main() {
    const limit : int = 10;
    limit = 11;
    return 0;
}
```

```text error
constw.sqt:3:5: error: cannot assign to `limit`: it is declared const [AssignToConst]
hint: declare it with `let` if it has to change
```

Tipi yazmamak:

```saqut title="notype.sqt"
int main() {
    let score = 10;
    return 0;
}
```

```text error
notype.sqt:2:9: error: `score` has no type (there is no type inference) [MissingTypeAnnotation]
hint: `score : type`
```

Bir adı tanımlamadan önce kullanmak:

```saqut title="noname.sqt"
int main() {
    print(score);
    let score : int = 10;
    return 0;
}
```

```text error
noname.sqt:2:11: error: unknown name `score` [UndefinedName]
```

## Alıştırma

100 liranız var ve tanesi 15 lira olan iki ekmek alıyorsunuz. Kalan parayı yazdırın. Fiyat için sabit kullanın.

<details>
<summary>Yanıt</summary>

```saqut title="ans.sqt"
int main() {
    let money : int = 100;
    const bread : int = 15;
    money -= bread;
    money -= bread;
    print(money);
    return 0;
}
```

```text output
70
```

</details>

Sırada: [veri tipleri](/tr/data-types/).
