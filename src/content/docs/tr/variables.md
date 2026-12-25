---
title: "Değişkenler ve Sabitler"
description: "Değişken bir değer tutan adlı bir yerdir; sabit, değeri bir kez verilen addır."
---

**Değişken**, bir değere verilen addır. Böylece değeri sonra yine kullanabilir ve değiştirebilirsiniz.

```saqut title="first.sqt"
int main() {
    let score = 10;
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

`let score = 10;` üç parçadan oluşur:

| Parça | Anlamı |
|---|---|
| `let` | yeni bir değişken tanımlanıyor |
| `score` | değişkenin adı |
| `= 10` | ilk değeri |

Her değişkenin bir de **tipi** vardır, yani tuttuğu değerin türü. `10` tam sayıdır; bu yüzden `score` değişkeninin tipi `int` olur. Sonradan da `int` kalır.

`score = 25;` aynı değişkene yeni bir değer koyar. `=` işareti "eşittir" demek değildir; "sağdaki değeri soldaki ada koy" demektir.

## Adlar

Bir ad İngiliz alfabesinin `a`-`z` ve `A`-`Z` harflerinden, rakamlardan ve `_` işaretinden oluşur. Rakamla başlayamaz. Büyük ve küçük harf farklıdır: `score` ile `Score` iki ayrı addır.

Bazı sözcükler dile aittir ve ad olamaz. `int`, `if`, `return` gibi programda yazdığınız sözcüklerin yanında şunlar da ayrılmıştır: `interface`, `virtual`, `override`, `extends`, `implements`, `protected`, `super`, `weak`, `static`, `in`, `unsafe`, `is`, `match`, `union`, `abstract`, `constructor`, `async`, `await`, `try`, `throw`, `finally`, `operator`, `typeof`, `instanceof`, `macro`, `defer`.

```saqut title="reserved.sqt"
int main() {
    let match = 1;
    return 0;
}
```

```text error
reserved.sqt:2:9: error: `match` is a reserved word and cannot be a name [UnsupportedSyntax]
hint: the word is reserved: choose another name
```

Bu listede `is` ile `defer` arasındaki sözcükler struct ya da class alanı, metot ve enum değeri adı olarak yine kullanılabilir.

## Sabitler

`const` ile tanımlanan ada başka bir değer verilemez. Önce `const` kullanın; değer değişmesi gerekiyorsa `let` yazın.

```saqut title="shop.sqt"
int main() {
    const price = 40;
    let count = 3;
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
    let width = 4, height = 5;
    let area : int = width * height;
    print(area);
    return 0;
}
```

```text output
20
```

## Tip ne zaman yazılır

Tip adın arkasına yazılır: `let score : int = 10;`. Tipi yalnız ilk değer aynı satırda onu gösteriyorsa yazmayabilirsiniz:

| İlk değer | Tip |
|---|---|
| `true`, `false` | `bool` |
| tam sayı: `10`, `-3`, `0xff` | `int` |
| noktalı sayı: `2.5` | `double` |
| metin: `"Ada"` | `string` |
| `new Counter()` | `Counter`, bkz. [sınıflar](/tr/classes/) |

Bunların dışında her durumda tip zorunludur: fonksiyon çağrısının ya da bir işlemin sonucu, başka bir değişken, dizi, [struct](/tr/structs/) ve `null`. Fonksiyonun parametreleri, dönüş tipi, struct ve sınıf alanları ve [`for..in`](/tr/for-in/) döngü değişkeni için de zorunludur.

```saqut title="typed.sqt"
int twice(n : int) {
    return n * 2;
}

int main() {
    let name : string = "Ada";
    let score : int = twice(5);
    let prices : int[] = [3, 4];
    print(name);
    print(score);
    print(prices.length);
    return 0;
}
```

```text output
Ada
10
2
```

Tipi yazmak hiçbir zaman yanlış değildir. Okuyana yardım ediyorsa ya da başka bir tip istiyorsanız yazın: `let big : long = 10;` gibi.

## Sık yapılan yanlışlar

Sabiti değiştirmeye çalışmak:

```saqut title="constw.sqt"
int main() {
    const limit = 10;
    limit = 11;
    return 0;
}
```

```text error
constw.sqt:3:5: error: cannot assign to `limit`: it is declared const [AssignToConst]
hint: declare it with `let` if it has to change
```

Satırdan anlaşılmayan yerde tipi yazmamak:

```saqut title="notype.sqt"
int twice(n : int) {
    return n * 2;
}

int main() {
    let score = twice(5);
    return 0;
}
```

```text error
notype.sqt:6:9: error: `score` has no type: only a literal or `new T(...)` lets you leave it out [MissingTypeAnnotation]
hint: write `score : int`
```

`int` için fazla büyük bir tam sayı. Tipi yazın, burada `long`:

```saqut title="big.sqt"
int main() {
    let people = 3000000000;
    return 0;
}
```

```text error
big.sqt:2:18: error: the literal 3000000000 does not fit int [LiteralOutOfRange]
hint: write the type: `let people : long = ...`
```

Bir adı tanımlamadan önce kullanmak:

```saqut title="noname.sqt"
int main() {
    print(score);
    let score = 10;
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
    let money = 100;
    const bread = 15;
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
