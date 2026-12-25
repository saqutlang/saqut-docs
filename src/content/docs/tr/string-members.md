---
title: "string"
description: "string tipinin bütün üyeleri."
tableOfContents:
  maxHeadingLevel: 4
---

`string` tipinin bütün üyeleri. Konumlar harfleri (kod noktaları) 0'dan sayar. Hiçbir üye metni değiştirmez. Tanıtımı [Metin işlemleri](/tr/strings/) sayfasında.

## Başvuru

`string` üyeleri import istemez. Tek istisna [`fromCodePoint`](/tr/string-members/#fromcodepoint).

İki üye daha dilin kendisindedir:

- `length : int`: harf sayısı.<br />`byteLength : int`: bayt sayısı.

[`join`](/tr/array-members/#join) `string[]` üyesidir.

**Hata tipleri**: her giriş [hatasının](/tr/errors/) `type` değerini söyler.

### at

```saqut signature
string at(index : int)
```

Bir harfi metin olarak verir.

**Parametreler**

- **index** (`int`): harfin konumu

**Hatalar**: `index` aralık dışındaysa panik verir.

### slice

```saqut signature
string slice(start : int, stop : int)
```

`start`'tan `stop`'a kadar (`stop` hariç) olan harfleri yeni bir metin olarak verir.

**Parametreler**

- **start** (`int`): alınan ilk harf
- **stop** (`int`): alınmayan ilk harf

**Hatalar**: `0 <= start <= stop <= length` değilse panik verir.

### split

```saqut signature
string[] split(separator : string)
```

Metni her `separator`'da keser ve parçaları verir. Boş ayırıcı her harf için bir parça verir. Boş metni bölmek tek bir boş parça verir.

**Parametreler**

- **separator** (`string`): kesilecek yer

### indexOf

```saqut signature
opt<int> indexOf(part : string)
opt<int> indexOf(part : string, first : int)
```

İlk `part`'ın konumunu verir, yoksa `null`. İkinci biçim aramaya `first` harfinden başlar. Boş `part` aramanın başladığı yerde bulunur.

**Parametreler**

- **part** (`string`): aranan metin
- **first** (`int`): başlanacak harf

**Hatalar**: İkinci biçim, `first` `0..length` dışındaysa panik verir.

### lastIndexOf

```saqut signature
opt<int> lastIndexOf(part : string)
```

Son `part`'ın konumunu verir, yoksa `null`. Boş `part` sonda bulunur.

**Parametreler**

- **part** (`string`): aranan metin

### contains

```saqut signature
bool contains(part : string)
```

`part`'ın metinde geçip geçmediğini söyler.

**Parametreler**

- **part** (`string`): aranan metin

### startsWith

```saqut signature
bool startsWith(prefix : string)
```

Metnin `prefix` ile başlayıp başlamadığını söyler.

**Parametreler**

- **prefix** (`string`): beklenen baş

### endsWith

```saqut signature
bool endsWith(suffix : string)
```

Metnin `suffix` ile bitip bitmediğini söyler.

**Parametreler**

- **suffix** (`string`): beklenen son

### replace

```saqut signature
string replace(
    target : string,
    replacement : string
)
```

Her `target`'ı `replacement` ile değiştirir. Boş `target` hiçbir şeyi değiştirmez.

**Parametreler**

- **target** (`string`): değiştirilecek metin
- **replacement** (`string`): yeni metin

### replaceFirst

```saqut signature
string replaceFirst(
    target : string,
    replacement : string
)
```

Yalnız ilk `target`'ı değiştirir. Boş `target` hiçbir şeyi değiştirmez.

**Parametreler**

- **target** (`string`): değiştirilecek metin
- **replacement** (`string`): yeni metin

### trim

```saqut signature
string trim()
```

İki uçtaki boşluk, sekme ve satır sonlarını (yalnız ASCII) atar.

### trimStart

```saqut signature
string trimStart()
```

[`trim`](/tr/string-members/#trim) gibidir, yalnız baştan.

### trimEnd

```saqut signature
string trimEnd()
```

[`trim`](/tr/string-members/#trim) gibidir, yalnız sondan.

### toUpper

```saqut signature
string toUpper()
string toUpper(language : string)
```

Metni Unicode kurallarıyla büyük harfe çevirir; bir harf iki olabilir (`ß`, `SS` olur). `"tr"` ya da `"az"` ile `i`, `İ` olur.

**Parametreler**

- **language** (`string`): `"tr"` ya da `"az"`; başka kod genel kuralları verir

### toLower

```saqut signature
string toLower()
string toLower(language : string)
```

Metni Unicode kurallarıyla küçük harfe çevirir. `"tr"` ya da `"az"` ile `I`, `ı` olur.

**Parametreler**

- **language** (`string`): `"tr"` ya da `"az"`; başka kod genel kuralları verir

### parse

```saqut signature
Result<byte> parse(
    type : byte,
    text : string
)
Result<int> parse(type : int, text : string)
Result<uint> parse(
    type : uint,
    text : string
)
Result<long> parse(
    type : long,
    text : string
)
Result<ulong> parse(
    type : ulong,
    text : string
)
Result<double> parse(
    type : double,
    text : string
)
Result<decimal> parse(
    type : decimal,
    text : string
)
```

Metinden sayı okur. Tipin üzerine yazılır: `int.parse("7")`. `double` nokta ve üs de kabul eder. Boşluk ve baştaki `+` kabul edilmez.

**Parametreler**

- **type**: noktadan önceki tip
- **text** (`string`): okunacak metin

**Hatalar**: Metin böyle bir sayı değildir ya da sayı tipe sığmaz. `decimal`, noktadan sonra 18'den çok basamakta da hata verir.

**Hata tipi**: `InvalidData`.

### toString

```saqut signature
string toString()
string toString()
string toString()
string toString()
string toString()
string toString()
string toString()
string toString()
string toString()
```

Değeri metin olarak verir, `as string` ile aynıdır; `bool`, `true` ya da `false` verir. Sayı tiplerinde, `bool`'da ve `string`'de vardır.

### countOf

```saqut signature
int countOf(part : string)
```

`part`'ın kaç kez geçtiğini, üst üste bindirmeden sayar: `"aaaa"` içinde `"aa"` iki kez vardır. Boş `part` 0 sayılır.

**Parametreler**

- **part** (`string`): sayılacak metin

### repeat

```saqut signature
string repeat(count : int)
```

Metni art arda `count` kez verir.

**Parametreler**

- **count** (`int`): kaç kez

**Hatalar**: `count` negatifse panik verir.

### padStart

```saqut signature
string padStart(length : int, fill : string)
```

Metin `length` harf olana kadar önüne `fill` koyar. Metin yeterince uzunsa ya da `fill` boşsa değişmez.

**Parametreler**

- **length** (`int`): istenen harf sayısı
- **fill** (`string`): eklenecek metin

### padEnd

```saqut signature
string padEnd(length : int, fill : string)
```

[`padStart`](/tr/string-members/#padstart) gibidir ama metnin sonuna ekler.

**Parametreler**

- **length** (`int`): istenen harf sayısı
- **fill** (`string`): eklenecek metin

### lines

```saqut signature
string[] lines()
```

Satırları, satır sonu olmadan verir. En sondaki satır sonu yeni satır eklemez; boş metnin satırı yoktur.

### words

```saqut signature
string[] words()
```

Boşluklar arasındaki parçaları verir. Hiçbiri boş değildir.

### removePrefix

```saqut signature
string removePrefix(prefix : string)
```

Metni `prefix` olmadan verir; onunla başlamıyorsa metnin kendisini.

**Parametreler**

- **prefix** (`string`): atılacak baş

### removeSuffix

```saqut signature
string removeSuffix(suffix : string)
```

Metni `suffix` olmadan verir; onunla bitmiyorsa metnin kendisini.

**Parametreler**

- **suffix** (`string`): atılacak son

### compare

```saqut signature
int compare(other : string)
```

-1, 0 ya da 1 verir: metin `other`'dan önce gelir, ona eşittir ya da sonra gelir. Sıra kod noktasına göredir, bir dilin alfabesine göre değil.

**Parametreler**

- **other** (`string`): karşılaştırılan metin

### codePoint

```saqut signature
uint codePoint()
```

İlk harfin numarasını verir.

**Hatalar**: Boş metinde panik verir.

### fromCodePoint

```saqut signature
string fromCodePoint(point : uint)
```

Bu numaralı harfi verir; [`codePoint`](/tr/string-members/#codepoint)'in tersidir. `import { fromCodePoint } from "string";` ister.

**Parametreler**

- **point** (`uint`): harfin numarası

**Hatalar**: Harf olmayan bir sayıda (vekil çift değeri ya da U+10FFFF üstü) panik verir.

### isDigit

```saqut signature
bool isDigit()
```

İlk harfin ASCII rakam (0-9) olup olmadığını söyler. Boş metinde `false`.

### isSpace

```saqut signature
bool isSpace()
```

İlk harfin boşluk olup olmadığını söyler; [`trim`](/tr/string-members/#trim)'in atmadığı Unicode boşlukları da sayılır. Boş metinde `false`.

### equalsIgnoreCase

```saqut signature
bool equalsIgnoreCase(other : string)
```

İki metnin yalnız büyük-küçük harfte ayrılıp ayrılmadığını söyler. Dil kuralı uygulanmaz: Türkçe `İ` ve `ı`, `i`'ye eşit değildir.

**Parametreler**

- **other** (`string`): karşılaştırılan metin

### isLetter

```saqut signature
bool isLetter()
```

İlk harfin herhangi bir alfabenin harfi olup olmadığını söyler. Rakam, işaret ve boş metinde `false`.

### floor

```saqut signature
decimal floor()
```

Bir [`decimal`](/tr/decimal/) değerini aşağı yuvarlar.

### ceil

```saqut signature
decimal ceil()
```

Bir `decimal` değerini yukarı yuvarlar.

### round

```saqut signature
decimal round()
decimal round(digits : int)
```

Bir `decimal` değerini en yakına yuvarlar, yarımlar sıfırdan uzağa gider. `digits` verilirse noktadan sonra o kadar basamak kalır.

**Parametreler**

- **digits** (`int`): kalacak basamak sayısı, 0-18; dışındaysa yakın sınır sayılır

## Örnekler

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
