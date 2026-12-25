---
title: "Hatalar"
description: "Beklenen başarısızlıklar Result değeri olarak döner; programdaki yanlışlar panic verir."
---

saQut'ta iki tür başarısızlık vardır. **Beklediğiniz** bir başarısızlık (bozuk girdi, öngörebildiğiniz sıfıra bölme) **`Result<T>`** tipinde bir değer olarak döner: ya bir `T` ya da bir hata. Programdaki bir **yanlış** (dizi dışı indeks) ise **panic** ile durur.

```saqut title="first.sqt"
Result<int> divide(a : int, b : int) {
    if (b == 0) {
        return Error("cannot divide by zero");
    }
    return a / b;
}

int main() {
    let good : int = divide(10, 2) catch e {
        print(e.message);
        yield 0;
    };
    print(good);

    let bad : int = divide(1, 0) catch e {
        print(e.message);
        yield 0;
    };
    print(bad);
    return 0;
}
```

```text output
5
cannot divide by zero
0
```

## Satır satır

- `Result<int>`, fonksiyonun ya bir `int` vereceğini ya da başarısız olacağını söyler.
- `return Error("...")` başarısızlıktır; düz `return` başarıdır.
- `catch e { ... }` hata varsa çalışır. `e.message` hata metnidir; `yield` yerine kullanılacak değeri verir.

## Hatayı yukarı iletmek

Çağrının sonundaki `?` başarıda değeri alır, başarısızlıkta içinde bulunulan fonksiyondan hatayı hemen döndürür. O fonksiyon da `Result` döndürmelidir. Yalnız yedek değer gerekiyorsa `??` yazın.

```saqut title="pass.sqt"
Result<int> parseAge(text : string) {
    let age : int = int.parse(text)?;
    if (age < 0) {
        return Error("age cannot be negative");
    }
    return age;
}

Result<int> ageInMonths(text : string) {
    let age : int = parseAge(text)?;
    return age * 12;
}

int main() {
    print(ageInMonths("3") ?? -1);
    print(ageInMonths("-3") ?? -1);
    let months : int = ageInMonths("abc") catch e {
        print(e.message);
        yield 0;
    };
    print(months);
    return 0;
}
```

```text output
36
-1
the text is not a valid number
0
```

`int.parse(text)` sayı okumanın güvenli yoludur; `long`, `uint`, `ulong`, `byte`, `double` ve `decimal` için de vardır.

## Değer olmadığında: Result<void>

Bazı fonksiyonlar başarısız olabilir ama geri verecek bir değerleri yoktur; [dosya yazmak](/tr/fs/) gibi. Tipleri `Result<void>` olur: `return;` başarıdır. `?` hatayı yukarı iletir, `catch` ise onu deyim olarak ele alır.

```saqut title="void.sqt"
Result<void> check(age : int) {
    if (age < 0) {
        return Error("age cannot be negative");
    }
    return;
}

int main() {
    check(5) catch e {
        print(e.message);
    };
    check(-1) catch e {
        print(e.message);
    };
    return 0;
}
```

```text output
age cannot be negative
```

## Yok sayılan Result

`Result` değerine hiç bakılmayan bir çağrı yazılabilir, ama hata kaybolur. `save` başarısız olduğu halde bu program `done` yazar:

```saqut title="warn.sqt"
Result<void> save(age : int) {
    if (age < 0) {
        return Error("age cannot be negative");
    }
    return;
}

int main() {
    save(-1);
    print("done");
    return 0;
}
```

```text output
done
```

`saqut check` ve editör bunun için uyarır:

```sh
saqut check warn.sqt
```

```text
warn.sqt:9:5: warning: the `Result<void>` of this call is ignored: a failure would go unnoticed [IgnoredResult]
  hint: handle the failure with `save(...) catch e { ... };` (`?` needs a function that returns a Result)
```

Uyarı programı durdurmaz. Hatayı `catch`, `?` ya da `??` ile ele alın.

## Deyim olarak catch ve else

Yukarıda `catch`'i deyim olarak gördünüz: `save(-1) catch e { ... };`. Blok `yield` istemez, başarı değeri bırakılır. [Opsiyonel](/tr/optional/) veren bir çağrıda aynı şey `else` ile yapılır: değer yoksa blok çalışır.

```saqut title="elsestmt.sqt"
int main() {
    let numbers : int[] = [4];
    numbers.pop() else {
        print("nothing to remove");
    };
    numbers.pop() else {
        print("nothing to remove");
    };
    print("go on");
    return 0;
}
```

```text output
nothing to remove
go on
```

`else` yalnız opsiyonel değerler içindir; `Result` için `catch` kullanın.

## panic

Panic yakalanamaz; `try` yoktur. `main` içinde programı 101 çıkış koduyla bitirir. [`spawn`](/tr/spawn/) ile açılan bir thread'de yalnız o thread biter. Önceden denetleyerek önleyin. Tam liste: [ne olunca ne durur](/tr/what-stops-when/).

```saqut title="panic.sqt"
int main() {
    let numbers : int[] = [];
    print(numbers[0]);
    return 0;
}
```

```text panic
panic: array index out of bounds at panic.sqt:3:11
```

## Sık yapılan yanlışlar

`Result`'ı değerin kendisiymiş gibi kullanmak:

```saqut title="ignore.sqt"
Result<int> one() {
    return 1;
}

int main() {
    let n : int = one();
    return 0;
}
```

```text error
ignore.sqt:6:19: error: cannot initialize int variable `n` with Result<int> [TypeMismatch]
hint: convert explicitly with `as`
```

`main` gibi hata döndüremeyen bir fonksiyonda `?` kullanmak:

```saqut title="question.sqt"
int main() {
    let n : int = int.parse("5")?;
    print(n);
    return 0;
}
```

```text error
question.sqt:2:19: error: `?` passes the failure up, so `main` must return a Result [ReturnTypeMismatch]
hint: handle it here with `catch e { ... }` or `??`
```

## Alıştırma

`["4", "x", "6"]` içindeki sayıları toplayın; sayı olmayan metinler 0 sayılsın.

<details>
<summary>Yanıt</summary>

```saqut title="ans.sqt"
int main() {
    let texts : string[] = ["4", "x", "6"];
    let total = 0;
    for (const t : string in texts) {
        total += int.parse(t) ?? 0;
    }
    print(total);
    return 0;
}
```

```text output
10
```

</details>

Sırada: [lambda](/tr/lambdas/).
