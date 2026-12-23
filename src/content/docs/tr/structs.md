---
title: "Struct'lar"
description: "Struct, adlı birkaç değeri tek bir değerde toplar."
---

**Struct**, adlı birkaç değeri, yani **alanlarını**, tek bir yeni tipte toplar.

```saqut title="first.sqt"
struct Book {
    title : string;
    pages : int;
}

int main() {
    let book : Book = {title = "Dune", pages = 412};
    print(book.title);
    book.pages = 500;
    print(book.pages);
    return 0;
}
```

```text output
Dune
500
```

## Satır satır

- `struct Book { ... }` tipi tanımlar. Her alanın bir adı ve tipi vardır.
- `{title = "Dune", pages = 412}` bir değer kurar. Her alan adıyla yazılır; sıra serbesttir.
- `book.title` alanı okur.

## Struct listesi

```saqut title="list.sqt"
struct Item {
    name : string;
    price : int;
}

int total(items : Item[]) {
    let sum : int = 0;
    for (const item : Item in items) {
        sum += item.price;
    }
    return sum;
}

int main() {
    let cart : Item[] = [{name = "pen", price = 15}, {name = "notebook", price = 40}];
    print(total(cart));
    return 0;
}
```

```text output
55
```

## Struct'lar paylaşılır

Bir struct'ı atamak ya da fonksiyona vermek kopyalamaz:

```saqut title="shared.sqt"
struct Point {
    x : int;
    y : int;
}

void moveRight(p : Point) {
    p.x += 1;
}

int main() {
    let a : Point = {x = 1, y = 1};
    let b : Point = a;
    moveRight(b);
    print(a.x);
    return 0;
}
```

```text output
2
```

Struct'ta yalnız alanlar bulunur. Veriye ait fonksiyonlar için bkz. [sınıflar](/tr/classes/).

## Sık yapılan yanlışlar

Eksik alan (yalnız [`opt`](/tr/optional/) alanlar atlanabilir):

```saqut title="missing.sqt"
struct Point {
    x : int;
    y : int;
}

int main() {
    let p : Point = {x = 1};
    return 0;
}
```

```text error
missing.sqt:7:21: error: missing field(s) of `Point`: y [TypeMismatch]
hint: every field that is not an opt must be given
```

Struct'lar `==` ile karşılaştırılamaz; alanları karşılaştırın:

```saqut title="eq.sqt"
struct Point {
    x : int;
}

int main() {
    let a : Point = {x = 1};
    let b : Point = {x = 1};
    print((a == b).toString());
    return 0;
}
```

```text error
eq.sqt:8:12: error: operator `==` cannot be applied to Point [InvalidOperandType]
```

## Alıştırma

Bir öğrenciyi adı ve notuyla tanımlayıp ikisini tek satırda yazdırın.

<details>
<summary>Yanıt</summary>

```saqut title="ans.sqt"
struct Student {
    name : string;
    grade : int;
}

int main() {
    let s : Student = {name = "Ada", grade = 95};
    print(s.name + ": " + s.grade.toString());
    return 0;
}
```

```text output
Ada: 95
```

</details>

Sırada: [enum'lar](/tr/enums/).
