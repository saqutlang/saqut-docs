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
    let s : string = "  one,two  ";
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
    let n : int = 42;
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

## Sayı okumak

- `Result<int> parse(text : string)`

Tipin üzerine yazılır: `int.parse("7")`. `byte`, `uint`, `long`, `ulong`, `double` ve [`decimal`](/tr/decimal/) için de vardır, her biri kendi tipini verir. Metin böyle bir sayı değilse hata verir.
