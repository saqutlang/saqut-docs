---
title: "Bool"
description: "bool iki değerden birini tutar: true ya da false."
---

`bool` iki değerden birini tutar: `true` (doğru) ya da `false` (yanlış). Evet-hayır sorusunun yanıtıdır.

```saqut title="first.sqt"
int main() {
    let age : int = 20;
    let adult : bool = age >= 18;
    print(adult.toString());
    print((age == 21).toString());
    return 0;
}
```

```text output
true
false
```

## Satır satır

- `age >= 18` bir **karşılaştırmadır**. Sonucu `bool`'dur.
- `==` iki değerin eşit olup olmadığını sorar. Tek `=` ise değişkene değer verir.

| Karşılaştırma | Soru |
|---|---|
| `==` | eşit mi? |
| `!=` | farklı mı? |
| `<`, `<=` | küçük mü? küçük ya da eşit mi? |
| `>`, `>=` | büyük mü? büyük ya da eşit mi? |

## Gerçekçi bir örnek

```saqut title="compare.sqt"
int main() {
    let stock : int = 0;
    let ordered : bool = false;

    let empty : bool = stock == 0;
    let mustOrder : bool = empty && !ordered;

    print(empty.toString());
    print(mustOrder.toString());
    return 0;
}
```

```text output
true
true
```

`&&` "ve", `!` "değil" demektir. Ayrıntısı [Koşullar](/tr/conditions/) sayfasında.

## Sık yapılan yanlış

Sayı, `bool` yerine geçmez:

```saqut title="notbool.sqt"
int main() {
    let done : bool = 1;
    return 0;
}
```

```text error
notbool.sqt:2:23: error: cannot initialize bool variable `done` with int [TypeMismatch]
hint: convert explicitly with `as`
```

## Alıştırma

14'ün çift olup olmadığını bir `bool` değişkende tutun. Bir sayının 2'ye bölümünden kalan, yani `number % 2`, 0 ise sayı çifttir.

<details>
<summary>Yanıt</summary>

```saqut title="ans.sqt"
int main() {
    let number : int = 14;
    let even : bool = number % 2 == 0;
    print(even.toString());
    return 0;
}
```

```text output
true
```

</details>

Sırada: [metin](/tr/text/).
