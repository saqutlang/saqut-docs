---
title: "Program Nedir"
description: "Program, bilgisayarın sırayla yerine getirdiği komutların listesidir."
---

Program, bilgisayarın birbiri ardına yerine getirdiği komutların listesidir. Bu listeyi, adı `.sqt` ile biten bir dosyaya metin olarak yazarsınız.

```saqut title="first.sqt"
// This line is a comment. The computer skips it.
int main() {
    print("Good morning");
    print("Have a nice day");
    return 0;
}
```

```text output
Good morning
Have a nice day
```

## Satır satır

- `// ...` bir **yorumdur**: kodu okuyan insanlar için not.
- `int main()` programın başladığı **fonksiyondur**. Fonksiyon, adı olan bir komut grubudur.
- `{` ve `}` grubun başını ve sonunu gösterir.
- `print("Good morning");` bir **komuttur**. Ekrana bir satır yazar.
- `;` komutu bitirir.
- `return 0;` programı bitirir ve sorunsuz tamamlandığını bildirir.

## Bilgisayar bunu nasıl okur

Bilgisayar önce dosyanın tamamını okuyup denetler. Bu adıma **derleme**, saQut'un bu işi yapan parçasına da **derleyici** denir. Derleyici bir yanlış bulursa hiçbir şey çalışmaz. Yanlış yoksa `main` içindeki komutlar yukarıdan aşağıya çalışır.

Bir dosyayı çalıştırmak için uçbirime şunu yazın:

```sh
saqut run first.sqt
```

## Sık yapılan yanlışlar

Unutulan `;`:

```saqut title="semi.sqt"
int main() {
    print("Good morning")
    return 0;
}
```

```text error
semi.sqt:2:26: error: `;` expected (end of statement), found: `return` [ExpectedSemicolon]
hint: add `;` at the end of the statement
```

`semi.sqt:2:26`, `semi.sqt` dosyasının 2. satırı, 26. sütunu demektir.

Fonksiyonun dışında kalan komut:

```saqut title="loose.sqt"
print("Good morning");
```

```text error
loose.sqt:1:1: error: top-level code is not allowed: put the code in main [TopLevelCode]
hint: only declarations (function, struct, class, enum, let, const, import) can be written at the top of a file
loose.sqt:1:1: error: no main function: define `int main() { ... }` [MissingMain]
```

## Alıştırma

Üç ayrı satıra `one`, `two` ve `three` yazan bir program yazın.

<details>
<summary>Yanıt</summary>

```saqut title="ans.sqt"
int main() {
    print("one");
    print("two");
    print("three");
    return 0;
}
```

```text output
one
two
three
```

</details>

Sırada: [değişkenler ve sabitler](/tr/variables/).
