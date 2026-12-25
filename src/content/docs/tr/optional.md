---
title: "opt ve Boş Değer"
description: "opt<T>, boş da olabilen T tipinde bir değerdir."
---

Bazen yanıt yoktur: arama bir şey bulmaz, birinin telefonu yoktur. **`opt<T>`**, "bir `T` ya da hiç" demektir. Hiç, `null` diye yazılır. Başka hiçbir tip `null` olamaz.

```saqut title="first.sqt"
opt<string> findName(id : int) {
    if (id == 1) {
        return "Ada";
    }
    return null;
}

int main() {
    print(findName(1) ?? "nobody");
    print(findName(2) ?? "nobody");
    return 0;
}
```

```text output
Ada
nobody
```

## Satır satır

- `opt<string>` sonuç tipidir: bir metin ya da hiç.
- `return null;` değer olmadığını söyler.
- `findName(2) ?? "nobody"` değer varsa onu, yoksa `??` sonrasını alır.

Derleyici, `T` gereken yerde `opt<T>` kullanmanıza izin vermez; böylece boş durum unutulamaz.

## Açmanın üç yolu

`??` yedek değer verir. `== null` sorar. `else { ... }` değer boşsa bir blok çalıştırır; blok `yield` ile yerine geçecek değeri verir ya da `return`, `break`, `continue` ile ayrılır.

```saqut title="else.sqt"
opt<int> half(n : int) {
    if (n % 2 == 0) {
        return n / 2;
    }
    return null;
}

int main() {
    let value : opt<int> = half(7);
    if (value == null) {
        print("no half");
    }

    let number : int = half(10) else {
        print("this does not run");
        return 1;
    };
    print(number);
    return 0;
}
```

```text output
no half
5
```

## Boş olabilen alanlar

`opt` alan, struct kurulurken atlanabilir:

```saqut title="field.sqt"
struct Person {
    name : string;
    phone : opt<string>;
}

int main() {
    let p : Person = {name = "Ada"};
    print(p.phone ?? "no phone");
    p.phone = "555";
    print(p.phone ?? "no phone");
    return 0;
}
```

```text output
no phone
555
```

## opt yazdırmak

Bir `opt<T>`'nin `toString()`'i içindeki değerin metni ya da `null`'dur. `print` de böyle yazar:

```saqut title="optprint.sqt"
opt<int> half(n : int) {
    if (n % 2 == 0) {
        return n / 2;
    }
    return null;
}

int main() {
    print(half(10));
    print(half(7));
    print("result: " + half(8).toString());
    let halves : opt<int>[] = [half(2), half(3)];
    print(halves);
    return 0;
}
```

```text output
5
null
result: 4
[1, null]
```

## Sık yapılan yanlışlar

`null` denetimi tipi değiştirmez; değeri `??` ya da `else` ile açın:

```saqut title="direct.sqt"
int main() {
    let a : opt<int> = 5;
    let b : int = a;
    return 0;
}
```

```text error
direct.sqt:3:19: error: cannot initialize int variable `b` with opt<int> [TypeMismatch]
hint: it may be `null`: take the value out with `x else { ... }`, or give another one with `x ?? other`
```

Düz bir tip `null` olamaz:

```saqut title="nullint.sqt"
int main() {
    let a : int = null;
    return 0;
}
```

```text error
nullint.sqt:2:19: error: `null` cannot be used as int: only an opt can be null [TypeMismatch]
hint: declare the type as `opt<int>`
```

## Alıştırma

Bir dizinin ilk elemanını, dizi boşsa -1 yazdırın. Sonra bir eleman ekleyip yeniden yazdırın.

<details>
<summary>Yanıt</summary>

```saqut title="ans.sqt"
int main() {
    let numbers : int[] = [];
    print(numbers.first() ?? -1);
    numbers.push(8);
    print(numbers.first() ?? -1);
    return 0;
}
```

```text output
-1
8
```

</details>

Sırada: [hatalar](/tr/errors/).
