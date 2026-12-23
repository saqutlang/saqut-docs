---
title: "String İşlemleri"
description: "Metinde arama, kesme, bölme ve birleştirme."
---

Bunlar bir [`string`](/tr/text/) üzerindeki işlemlerdir. Hiçbiri metni değiştirmez; yeni bir değer döndürür.

```saqut title="first.sqt"
int main() {
    let text : string = "  Hello, world  ";
    let clean : string = text.trim();
    print(clean);
    print(clean.length);
    print(clean.slice(0, 5));
    print(clean.at(7));
    return 0;
}
```

```text output
Hello, world
12
Hello
w
```

## Satır satır

- `trim()` iki uçtaki boşluk, sekme ve satır sonlarını atar.
- `slice(a, b)` `a` indeksinden `b`'ye kadar olan harfleri alır; `b` dahil değildir.
- `at(i)` 0'dan sayarak `i` indeksindeki tek harftir.

## Harfleri tek tek gezmek

İki yol vardır. Yalnız harfler gerekiyorsa `for .. in` kullanın. Konum da gerekiyorsa `at(i)` ile sayın.

```saqut title="letters.sqt"
int main() {
    let word : string = "ışık";
    for (const letter : string in word) {
        print(letter);
    }
    for (let i : int = 0; i < word.length; i += 1) {
        print(i.toString() + ": " + word.at(i));
    }
    print("merhaba".at(1));
    return 0;
}
```

```text output
ı
ş
ı
k
0: ı
1: ş
2: ı
3: k
e
```

`"merhaba".at(1)` sonucu `"e"` olur, çünkü sayma 0'dan başlar. `ş` gibi bir harf `at`, `slice` ve `length` için tek harftir; bu tür harfler içeren uzun metinlerde de iki yol da hızlıdır. `word[1]` yoktur; `word.at(1)` yazın.

## Arama ve değiştirme

```saqut title="search.sqt"
int main() {
    let file : string = "report.txt";
    print(file.endsWith(".txt").toString());
    print(file.startsWith("data").toString());
    print(file.contains("port").toString());
    print(file.indexOf(".") ?? -1);
    print(file.replace(".txt", ".md"));
    return 0;
}
```

```text output
true
false
true
6
report.md
```

`indexOf` bir [`opt<int>`](/tr/optional/) verir: eşleşme olmayabilir.

## Bölme ve birleştirme

```saqut title="split.sqt"
int main() {
    let line : string = "red,green,blue";
    let colors : string[] = line.split(",");
    print(colors.length);
    print(colors[1]);
    print(colors.join(" and "));
    return 0;
}
```

```text output
3
green
red and green and blue
```

`join`, `string[]` üyesidir ve ayırıcıyı parçaların arasına koyar.

## Sıra ve uzunluk

`<` ve `>` metinleri bayt bayt karşılaştırır; bu yüzden İngiliz alfabesindeki bütün büyük harfler küçüklerden önce gelir. Dil kuralları (Türkçe sıralama gibi) uygulanmaz. `length` harfleri, `byteLength` onları saklamak için kullanılan baytları sayar.

```saqut title="order.sqt"
int main() {
    print(("apple" < "banana").toString());
    print(("Zoo" < "apple").toString());
    let word : string = "kuş";
    print(word.length);
    print(word.byteLength);
    return 0;
}
```

```text output
true
true
3
4
```

## Sık yapılan yanlışlar

```saqut title="out.sqt"
int main() {
    let s : string = "abc";
    print(s.at(5));
    return 0;
}
```

```text panic
panic: array index out of bounds at out.sqt:3:11
```

Metinde köşeli parantez çalışmaz; `at` kullanın:

```saqut title="index.sqt"
int main() {
    let s : string = "abc";
    print(s[0]);
    return 0;
}
```

```text error
index.sqt:3:11: error: only an array can be indexed, found string [InvalidOperandType]
```

## Alıştırma

`"one two three"` içindeki sözcükleri sayın.

<details>
<summary>Yanıt</summary>

```saqut title="ans.sqt"
int main() {
    let sentence : string = "one two three";
    print(sentence.split(" ").length);
    return 0;
}
```

```text output
3
```

</details>

Sırada: [struct'lar](/tr/structs/).
