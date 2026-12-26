---
title: "Enum'lar"
description: "Enum, değeri belirli adlardan biri olan bir tiptir."
---

**Enum**, değeri sizin sıraladığınız adlardan biri olan bir tiptir. Anlamı belli olmayan sayı ya da metinlerin yerine derleyicinin tanıdığı adlar koyar.

```saqut title="first.sqt"
enum Color { Red, Green, Blue }

int main() {
    let c : Color = Color.Green;
    switch (c) {
        case Color.Red:
            print("stop");
        case Color.Green:
            print("go");
        case Color.Blue:
            print("look");
    }
    return 0;
}
```

```text output
go
```

## Satır satır

`enum Color { Red, Green, Blue }` tipi tanımlar. Değer `Color.Green` diye yazılır. Enum üzerinde bir [`switch`](/tr/switch/) her değeri ele almak zorundadır; yeni bir değer eklerseniz güncellenecek her yeri derleyici gösterir. Her `case` kendi satırlarıyla biter, sonuna `break` gerekmez.

Son addan sonra virgül yazılabilir: `enum Color { Red, Green, Blue, }`.

## Adların arkasındaki sayılar

Her değerin bir sayısı vardır: siz vermezseniz ilki 0, her sonraki bir fazlasıdır. `as int` sayıyı okur. `from` ters yönde çalışır ve başarısız olabilir, bu yüzden [`Result`](/tr/errors/) döndürür.

```saqut title="numbers.sqt"
enum Level { Low = 1, Medium, High = 10 }

int main() {
    print(Level.Low as int);
    print(Level.Medium as int);
    print(Level.High as int);

    let known : Level = Level.from(10) ?? Level.Low;
    let unknown : Level = Level.from(7) ?? Level.Low;
    print(known as int);
    print(unknown as int);
    return 0;
}
```

```text output
1
2
10
10
1
```

## Enum değerini yazdırmak

`toString()` değerin adını verir; `print` de, dizi içinde bile, böyle yazar:

```saqut title="enumprint.sqt"
enum Color { Red, Green, Blue }

int main() {
    let c : Color = Color.Green;
    print(c);
    print("color: " + c.toString());
    let all : Color[] = [Color.Red, Color.Blue];
    print(all);
    return 0;
}
```

```text output
Green
color: Green
[Red, Blue]
```

## Sık yapılan yanlışlar

```saqut title="missing.sqt"
enum Color { Red, Green, Blue }

int main() {
    let c : Color = Color.Red;
    switch (c) {
        case Color.Red:
            print("red");
    }
    return 0;
}
```

```text error
missing.sqt:5:5: error: the switch does not handle Color.Green, Color.Blue [TypeMismatch]
hint: add the missing case(s) or a `default`
```

Enum bir `int` değildir:

```saqut title="implicit.sqt"
enum Color { Red, Green }

int main() {
    let n : int = Color.Red;
    return 0;
}
```

```text error
implicit.sqt:4:19: error: cannot initialize int variable `n` with Color [TypeMismatch]
hint: convert explicitly with `as`
```

## Alıştırma

Dört yönden oluşan bir enum ve karşı yönü metin olarak döndüren bir fonksiyon yazın.

<details>
<summary>Yanıt</summary>

```saqut title="ans.sqt"
enum Direction { North, South, East, West }

string opposite(d : Direction) {
    return switch (d) {
        case Direction.North: yield "South";
        case Direction.South: yield "North";
        case Direction.East: yield "West";
        case Direction.West: yield "East";
    };
}

int main() {
    print(opposite(Direction.East));
    return 0;
}
```

```text output
West
```

</details>

Sırada: [opt ve boş değer](/tr/optional/).
