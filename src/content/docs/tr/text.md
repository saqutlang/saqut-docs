---
title: "Metin"
description: "string, çift tırnak arasında yazılan metni tutar."
---

`string` metin tutar. Koda yazılan metin çift tırnak arasına alınır.

```saqut title="first.sqt"
int main() {
    let name = "Ada";
    let greeting : string = "Hello, " + name;
    print(greeting);
    print(greeting.length);
    return 0;
}
```

```text output
Hello, Ada
10
```

## Satır satır

- `"Hello, " + name` iki metni birleştirip yeni bir metin üretir.
- `greeting.length` metindeki harf sayısıdır.

Bir `string` oluşturulduktan sonra değiştirilemez. Birleştirme yeni bir metin verir, eskiler olduğu gibi kalır.

## Özel karakterler

`\` işareti bir **kaçış** başlatır: doğrudan yazılamayan karakteri yazmanın yoludur.

```saqut title="escape.sqt"
int main() {
    print("first\nsecond");
    print("a\tb");
    print("She said \"yes\"");
    print("C:\\temp");
    return 0;
}
```

```text output
first
second
a	b
She said "yes"
C:\temp
```

| Kaçış | Karakter |
|---|---|
| `\n` | yeni satır |
| `\t` | sekme |
| `\r` | satır başı |
| `\"` | çift tırnak |
| `\\` | ters eğik çizgi |

Süslü parantez iki kez yazılır. Metindeki tek `{` ya da `}`, dilin sonraki bir sürümü için ayrılmıştır; derleyici kabul etmez:

```saqut title="braces.sqt"
int main() {
    print("{{ \"name\": \"Ada\" }}");
    return 0;
}
```

```text output
{ "name": "Ada" }
```

| Yazılan | Karakter |
|---|---|
| `{{` | `{` |
| `}}` | `}` |

## Metin ve sayı

Sayıyı metne eklemek için önce sayıyı metne çevirin:

```saqut title="numbers.sqt"
int main() {
    let apples = 3;
    print("Apples: " + apples.toString());
    print("Apples: " + (apples as string));
    return 0;
}
```

```text output
Apples: 3
Apples: 3
```

## Sık yapılan yanlış

```saqut title="plusint.sqt"
int main() {
    let apples : int = 3;
    print("Apples: " + apples);
    return 0;
}
```

```text error
plusint.sqt:3:11: error: operator `+` needs operands of the same type, found string and int [TypeMismatch]
hint: convert one side explicitly with `as`
```

Metinde arama, bölme ve kesme [string işlemleri](/tr/strings/) sayfasında.

## Alıştırma

Bir ad ile bir soyadı aralarında boşlukla birleştirin. Sonucu ve uzunluğunu yazdırın.

<details>
<summary>Yanıt</summary>

```saqut title="ans.sqt"
int main() {
    let first = "Grace";
    let last = "Hopper";
    let full : string = first + " " + last;
    print(full);
    print(full.length);
    return 0;
}
```

```text output
Grace Hopper
12
```

</details>

Sırada: [operatörler](/tr/operators/).
