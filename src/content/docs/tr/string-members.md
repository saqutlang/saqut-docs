---
title: "string"
description: "string tipinin bütün üyeleri."
---

`string`'in bütün üyeleri. Konumlar 0'dan başlayarak harfleri (kod noktalarını) sayar. Hiçbir üye metni değiştirmez. Tanıtımı [string işlemleri](/tr/strings/) sayfasında.

| İmza | Verdiği | Hata |
|---|---|---|
| `length : int` | harf sayısı | |
| `byteLength : int` | bayt sayısı | |
| `string at(index : int)` | tek harf | indeks aralık dışıysa panic |
| `string slice(start : int, stop : int)` | `start`'tan `stop`'a kadar harfler | `0 <= start <= stop <= length` değilse panic |
| `opt<int> indexOf(part : string)` | ilk eşleşmenin konumu ya da `null` | |
| `bool contains(part : string)` | geçip geçmediği | |
| `bool startsWith(prefix : string)` | | |
| `bool endsWith(suffix : string)` | | |
| `string[] split(separator : string)` | parçalar; boş ayırıcı harfleri verir | |
| `string replace(target : string, replacement : string)` | her eşleşme değişir; boş hedef bir şey değiştirmez | |
| `string trim()` | uçlardaki boşluk, sekme ve satır sonu olmadan | |

```saqut title="read.sqt"
int main() {
    let s = "  one,two  ";
    let t : string = s.trim();
    print(t);
    print(t.length);
    print(t.byteLength);
    print(t.at(0));
    print(t.slice(0, 3));
    print(t.indexOf("two") ?? -1);
    print(t.contains(",").toString());
    print(t.startsWith("one").toString());
    print(t.endsWith("two").toString());
    return 0;
}
```

```text output
one,two
7
7
o
one
4
true
true
true
```

```saqut title="build.sqt"
int main() {
    let parts : string[] = "a-b-c".split("-");
    print(parts.toString());
    print(parts.join("+"));
    print("aaa".replace("a", "b"));
    print("abc".split("").toString());
    let n = 42;
    print(n.toString());
    let r : Result<int> = int.parse("7");
    print(r ?? 0);
    return 0;
}
```

```text output
["a", "b", "c"]
a+b+c
bbb
["a", "b", "c"]
42
7
```

`join`, `string[]` üyesidir.

## Diğer üyeler

| İmza | Ne verir | Hata |
|---|---|---|
| `opt<int> indexOf(part, first : int)` | `first` harfinden itibaren ilk eşleşme | `first` `0..length` dışındaysa panik |
| `opt<int> lastIndexOf(part)` | son eşleşmenin yeri | |
| `int countOf(part)` | üst üste binmeden kaç kez geçtiği | |
| `string replaceFirst(target, replacement)` | yalnız ilk eşleşme değişir | |
| `string repeat(count)` | metin `count` kez | `count` negatifse panik |
| `string padStart(length, fill)`, `padEnd(length, fill)` | `length` harf olana kadar doldurur | |
| `string trimStart()`, `trimEnd()` | yalnız bir ucu kırpar | |
| `string[] lines()` | satırlar | |
| `string[] words()` | boşluklar arasındaki parçalar | |
| `string removePrefix(prefix)`, `removeSuffix(suffix)` | o baş ya da son olmadan | |
| `int compare(other)` | kod noktası sırasına göre -1, 0 ya da 1 | |
| `uint codePoint()` | ilk harfin numarası | boş metinde panik |
| `bool isDigit()`, `isSpace()`, `isLetter()` | ilk harf hakkında; `isDigit` yalnız ASCII | |
| `string toUpper()`, `toLower()` | Unicode kurallarıyla harf büyüklüğü | |
| `string toUpper(language)`, `toLower(language)` | `"tr"` ya da `"az"` ile noktalı ve noktasız i | |
| `bool equalsIgnoreCase(other)` | büyük küçük harf dışında eşit | |

- `string fromCodePoint(point : uint)`<br />`codePoint`'in tersidir; `import { fromCodePoint } from "string";` ile alınır. Harf olmayan bir sayıda panik verir.

```saqut title="str.sqt"
import { fromCodePoint } from "string";

int main() {
    let s : string = "one two one";
    print(s.indexOf("one", 1) ?? -1);
    print(s.lastIndexOf("one") ?? -1);
    print(s.countOf("one"));
    print(s.replaceFirst("one", "1"));
    print("ab".repeat(3));
    print("[" + "7".padStart(3, "0") + "]");
    print("[" + "7".padEnd(3, ".") + "]");
    print("[" + "  x  ".trimStart() + "]");
    print("[" + "  x  ".trimEnd() + "]");
    print("a\nb\r\nc\n".lines().toString());
    print("  big  red dog ".words().toString());
    print("v1.0".removePrefix("v"));
    print("cat.png".removeSuffix(".png"));
    print("a".compare("b"));
    print("A".codePoint() as int);
    print(fromCodePoint(350));
    print("7".isDigit().toString());
    print(" ".isSpace().toString());
    print("ş".isLetter().toString());
    print("istanbul".toUpper());
    print("istanbul".toUpper("tr"));
    print("IĞDIR".toLower("tr"));
    print("Hi".toLower());
    print("Hi".equalsIgnoreCase("hI").toString());
    return 0;
}
```

```text output
8
8
2
1 two one
ababab
[007]
[7..]
[x  ]
[  x]
["a", "b", "c"]
["big", "red", "dog"]
1.0
cat
-1
65
Ş
true
true
true
ISTANBUL
İSTANBUL
ığdır
hi
true
```

[`decimal`](/tr/decimal/) tipinin kendi yuvarlama üyeleri vardır: `floor()`, `ceil()`, `round()` ve `round(digits)`.

```saqut title="dec.sqt"
int main() {
    let price : decimal = 19.955;
    print(price.floor().toString());
    print(price.ceil().toString());
    print(price.round().toString());
    print(price.round(2).toString());
    print(price.toString());
    return 0;
}
```

```text output
19
20
20
19.96
19.955
```

## Sayı okumak

- `Result<int> parse(text : string)`

Tipin üzerine yazılır: `int.parse("7")`. `byte`, `uint`, `long`, `ulong`, `double` ve [`decimal`](/tr/decimal/) için de vardır, her biri kendi tipini verir. Metin böyle bir sayı değilse hata verir.
