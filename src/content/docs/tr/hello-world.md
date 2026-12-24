---
title: İlk Program
description: İlk saQut programınızı yazın, çalıştırın ve değiştirin.
---

`hello.sqt` adında bir dosya oluşturun:

```saqut title="hello.sqt"
int main() {
    print("Hello, saQut");
    return 0;
}
```

```text output
Hello, saQut
```

Çalıştırın:

```sh
saqut run hello.sqt
```

## Parçaları

- `int main()` programın başladığı yerdir. Her programda bir `main` olmalıdır; kod bir fonksiyonun dışında duramaz.
- `print` bir satır yazar. Bir `string` ya da `int` alır.
- `return 0;` programı 0 çıkış koduyla bitirir. Değer döndürmeyen `void main()` de yazılabilir.
- Komutlar `;` ile biter, bloklar `{ }` içine yazılır.

## Değişkenler ve döngü

Bir değişken `let` ya da `const`, bir ad ve bir değerle tanımlanır. Tipi, yani tuttuğu değerin türü, adın arkasına yazılır. Burada `0` ve `5` tam sayı oldukları için tip yazılmamıştır. Bkz. [değişkenler](/tr/variables/).

```saqut title="sum.sqt"
int main() {
    const limit = 5;
    let total = 0;
    for (let i = 1; i <= limit; i += 1) {
        total += i;
    }
    print(total);
    return 0;
}
```

```text output
15
```

## Başka tipleri yazdırmak

`print` bir `string` ya da `int` alır. Diğer değerler için `toString()` çağırın:

```saqut title="values.sqt"
void main() {
    let ratio = 0.5;
    let ready = true;
    let numbers : int[] = [1, 2, 3];
    print(ratio.toString());
    print(ready.toString());
    print(numbers.toString());
}
```

```text output
0.5
true
[1, 2, 3]
```

## Derleyici programı reddettiğinde

Tipler kendiliğinden değişmez. Bu program bir `int` değişkene metin atıyor:

```saqut title="wrong.sqt"
int main() {
    let count : int = "three";
    return 0;
}
```

```text error
wrong.sqt:2:23: error: cannot initialize int variable `count` with string [TypeMismatch]
hint: convert explicitly with `as`
```

Hiçbir şey çalışmaz. İleti dosyayı, satırı ve sütunu, çoğu zaman da bir ipucu verir.

## Çalışan program panic verdiğinde

Bazı yanlışlar ancak program çalışırken görülür:

```saqut title="outside.sqt"
int main() {
    let numbers : int[] = [1, 2, 3];
    let i = 3;
    print(numbers[i]);
    return 0;
}
```

```text panic
panic: array index out of bounds at outside.sqt:4:11
```

Panic programı 101 çıkış koduyla bitirir. Yakalanamaz.

Sırada: [program nedir](/tr/program/). Java, C#, JavaScript ya da Go biliyorsanız [başka dilden gelenler](/tr/coming-from/) sayfasını okuyun. [saQut Nedir](/tr/what-is-saqut/) sayfası dilin parçalarını ve durumlarını listeliyor.
