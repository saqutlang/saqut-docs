---
title: "json"
description: "Veri için yaygın bir metin biçimi olan JSON'u okumak ve yazmak."
tableOfContents:
  maxHeadingLevel: 4
---

**JSON**, birçok programın veri alışverişinde kullandığı bir metin biçimidir. İçinde sayılar, metinler, `true`, `false`, `null`, `[...]` listeleri ve `{...}` nesneleri bulunur; nesne, adlandırılmış değerlerin listesidir. `json` modülü metni bir `Json` değerine okur ve yeniden metne yazar.

## Başvuru

`json` modülünün dışa aktardığı bütün adlar. Metotlar için import gerekmez.

**Hata tipleri**: her giriş [hatasının](/tr/errors/) `type` değerini söyler.

### parseJson

```saqut signature
Result<Json> parseJson(text : string)
```

Metnin tamamını bir JSON değeri olarak okur. Metin standarda uymalıdır: yorum yok, son öğeden sonra virgül yok, nesnede aynı ad iki kez yok, bayt sırası işareti yok, en çok 512 düzey.

**Parametreler**

- **text** (`string`): JSON metni

**Dönüş**: bir [`Json`](/tr/json/#json).

**Hatalar**: Metin geçerli JSON değilse; ileti satırı, sütunu ve neyin beklendiğini söyler.

**Hata tipi**: 512'den çok düzey için `LimitReached`, öteki durumlar için `InvalidData`.

### newJsonObject

```saqut signature
Json newJsonObject()
```

Boş bir nesne yapar.

**Dönüş**: bir [`Json`](/tr/json/#json).

### newJsonArray

```saqut signature
Json newJsonArray()
```

Boş bir liste yapar.

**Dönüş**: bir [`Json`](/tr/json/#json).

### Json

```saqut signature
struct Json {
    tag : JsonKind;
    payload : string;
    contents : opt<JsonContents>;
}
```

Bir JSON değeri: sayı, metin, `true`, `false`, `null`, liste ya da nesne. [`parseJson`](/tr/json/#parsejson), [`newJsonObject`](/tr/json/#newjsonobject) ya da [`newJsonArray`](/tr/json/#newjsonarray) ile alınır. Kullanacağınız bir alanı yoktur.

**Alanlar**

- **tag** (`JsonKind`): kütüphane kullanır
- **payload** (`string`): kütüphane kullanır
- **contents** (`opt<JsonContents>`): kütüphane kullanır

#### Json.isNull

```saqut signature
bool isNull()
```

Değer `null` mı?

**Dönüş**: `true` ya da `false`.

#### Json.isBool

```saqut signature
bool isBool()
```

Değer `true` ya da `false` mu?

**Dönüş**: `true` ya da `false`.

#### Json.isNumber

```saqut signature
bool isNumber()
```

Değer sayı mı?

**Dönüş**: `true` ya da `false`.

#### Json.isString

```saqut signature
bool isString()
```

Değer metin mi?

**Dönüş**: `true` ya da `false`.

#### Json.isArray

```saqut signature
bool isArray()
```

Değer liste mi?

**Dönüş**: `true` ya da `false`.

#### Json.isObject

```saqut signature
bool isObject()
```

Değer nesne mi?

**Dönüş**: `true` ya da `false`.

#### Json.asString

```saqut signature
Result<string> asString()
```

Metni verir.

**Dönüş**: metin.

**Hatalar**: Değer metin değilse.

**Hata tipi**: `InvalidData`.

#### Json.asBool

```saqut signature
Result<bool> asBool()
```

`bool` değerini verir.

**Dönüş**: değer.

**Hatalar**: Değer `true` ya da `false` değilse.

**Hata tipi**: `InvalidData`.

#### Json.asInt

```saqut signature
Result<int> asInt()
```

Sayıyı `int` olarak verir. Sayı siz isteyene kadar metin olarak durur; yolda yuvarlanmaz.

**Dönüş**: sayı.

**Hatalar**: Değer sayı değilse, nokta ya da üs ile yazılmışsa veya `int` türüne sığmıyorsa.

**Hata tipi**: `InvalidData`.

#### Json.asLong

```saqut signature
Result<long> asLong()
```

[`Json.asInt`](/tr/json/#jsonasint) gibidir, `long` verir.

**Dönüş**: sayı.

**Hatalar**: Değer sayı değilse, nokta ya da üs ile yazılmışsa veya `long` türüne sığmıyorsa.

**Hata tipi**: `InvalidData`.

#### Json.asDouble

```saqut signature
Result<double> asDouble()
```

Sayıyı `double` olarak verir.

**Dönüş**: sayı.

**Hatalar**: Değer sayı değilse.

**Hata tipi**: `InvalidData`.

#### Json.has

```saqut signature
bool has(name : string)
```

Bu adda bir alan var mı?

**Parametreler**

- **name** (`string`): alan adı

**Dönüş**: `true` ya da `false`; değer nesne değilse `false`.

#### Json.get

```saqut signature
Result<Json> get(name : string)
```

Bir alanın değerini verir.

**Parametreler**

- **name** (`string`): alan adı

**Dönüş**: bir [`Json`](/tr/json/#json).

**Hatalar**: Değer nesne değilse ya da alan yoksa.

**Hata tipi**: Alan yoksa `NotFound`, değer nesne değilse `InvalidData`.

#### Json.getString

```saqut signature
Result<string> getString(name : string)
```

[`Json.get`](/tr/json/#jsonget) ile [`Json.asString`](/tr/json/#jsonasstring) tek adımda.

**Parametreler**

- **name** (`string`): alan adı

**Dönüş**: metin.

**Hatalar**: Alan yoksa ya da metin değilse veya değer nesne değilse.

**Hata tipi**: Alan yoksa `NotFound`, tür uyuşmuyorsa `InvalidData`.

#### Json.getBool

```saqut signature
Result<bool> getBool(name : string)
```

[`Json.get`](/tr/json/#jsonget) ile [`Json.asBool`](/tr/json/#jsonasbool) tek adımda.

**Parametreler**

- **name** (`string`): alan adı

**Dönüş**: değer.

**Hatalar**: [`Json.get`](/tr/json/#jsonget) ve [`Json.asBool`](/tr/json/#jsonasbool) ile aynı.

**Hata tipi**: Alan yoksa `NotFound`, tür uyuşmuyorsa `InvalidData`.

#### Json.getInt

```saqut signature
Result<int> getInt(name : string)
```

[`Json.get`](/tr/json/#jsonget) ile [`Json.asInt`](/tr/json/#jsonasint) tek adımda.

**Parametreler**

- **name** (`string`): alan adı

**Dönüş**: sayı.

**Hatalar**: [`Json.get`](/tr/json/#jsonget) ve [`Json.asInt`](/tr/json/#jsonasint) ile aynı.

**Hata tipi**: Alan yoksa `NotFound`, tür uyuşmuyorsa `InvalidData`.

#### Json.getLong

```saqut signature
Result<long> getLong(name : string)
```

[`Json.get`](/tr/json/#jsonget) ile [`Json.asLong`](/tr/json/#jsonaslong) tek adımda.

**Parametreler**

- **name** (`string`): alan adı

**Dönüş**: sayı.

**Hatalar**: [`Json.get`](/tr/json/#jsonget) ve [`Json.asLong`](/tr/json/#jsonaslong) ile aynı.

**Hata tipi**: Alan yoksa `NotFound`, tür uyuşmuyorsa `InvalidData`.

#### Json.getDouble

```saqut signature
Result<double> getDouble(name : string)
```

[`Json.get`](/tr/json/#jsonget) ile [`Json.asDouble`](/tr/json/#jsonasdouble) tek adımda.

**Parametreler**

- **name** (`string`): alan adı

**Dönüş**: sayı.

**Hatalar**: [`Json.get`](/tr/json/#jsonget) ve [`Json.asDouble`](/tr/json/#jsonasdouble) ile aynı.

**Hata tipi**: Alan yoksa `NotFound`, tür uyuşmuyorsa `InvalidData`.

#### Json.items

```saqut signature
Result<Json[]> items()
```

Listenin değerlerini verir. Listenin kendi dizisidir; sonraki `push` onda görünür.

**Dönüş**: bir [`Json`](/tr/json/#json) dizisi.

**Hatalar**: Değer liste değilse.

**Hata tipi**: `InvalidData`.

#### Json.keys

```saqut signature
Result<string[]> keys()
```

Nesnenin alan adlarını, okunma ya da yazılma sırasıyla verir.

**Dönüş**: adlardan oluşan yeni bir dizi.

**Hatalar**: Değer nesne değilse.

**Hata tipi**: `InvalidData`.

#### Json.count

```saqut signature
Result<int> count()
```

Listenin öğelerini ya da nesnenin alanlarını sayar.

**Dönüş**: sayı.

**Hatalar**: Değer ne liste ne nesne ise.

**Hata tipi**: `InvalidData`.

#### Json.set

```saqut signature
void set(name : string, value : Json)
void set(name : string, value : string)
void set(name : string, value : int)
void set(name : string, value : long)
void set(name : string, value : double)
void set(name : string, value : bool)
```

Nesneye bir alan koyar ya da olanı değiştirir. `Json` değeri kopyalanmaz: sonradan değiştirirseniz nesnedeki de değişir.

**Parametreler**

- **name** (`string`): alan adı
- **value** (`Json` ya da `string` ya da `int` ya da `long` ya da `double` ya da `bool`): yeni değer

Nesne olmayan bir değerde çağırmak programı [panic](/tr/errors/) ile durdurur.

#### Json.push

```saqut signature
void push(value : Json)
void push(value : string)
void push(value : int)
void push(value : long)
void push(value : double)
void push(value : bool)
```

Listenin sonuna değer ekler. `Json` değeri kopyalanmaz.

**Parametreler**

- **value** (`Json` ya da `string` ya da `int` ya da `long` ya da `double` ya da `bool`): eklenecek değer

Liste olmayan bir değerde çağırmak programı [panic](/tr/errors/) ile durdurur.

#### Json.setNull

```saqut signature
void setNull(name : string)
```

Bir alana `null` yazar.

**Parametreler**

- **name** (`string`): alan adı

[`Json.set`](/tr/json/#jsonset) gibi, nesne olmayan değerde panic olur.

#### Json.pushNull

```saqut signature
void pushNull()
```

Listenin sonuna `null` ekler.

[`Json.push`](/tr/json/#jsonpush) gibi, liste olmayan değerde panic olur.

#### Json.toString

```saqut signature
Result<string> toString()
```

Değeri boşluksuz JSON olarak yazar.

**Dönüş**: metin.

**Hatalar**: Bir metin ya da ad UTF-8 değilse, bir sayı sonsuz ya da "sayı değil" ise veya 512'den çok düzey varsa (kendini içeren liste de böyledir).

**Hata tipi**: UTF-8 olmayan metin ya da yazılamayan sayı için `InvalidArgument`, 512'den çok düzey için `LimitReached`.

#### Json.toPrettyString

```saqut signature
Result<string> toPrettyString()
```

[`Json.toString`](/tr/json/#jsontostring) gibidir; her alan ya da öğe ayrı satırda, iki boşluk içeriden.

**Dönüş**: metin.

**Hatalar**: [`Json.toString`](/tr/json/#jsontostring) ile aynı.

**Hata tipi**: UTF-8 olmayan metin ya da yazılamayan sayı için `InvalidArgument`, 512'den çok düzey için `LimitReached`.

## İlk örnek

```saqut title="first.sqt"
import { parseJson, Json } from "json";

Result<void> work() {
    // in a saQut string `{` and `}` are written twice
    let city : Json = parseJson("{{\"name\": \"London\", \"people\": 8800000}}")?;
    print(city.getString("name")?);
    print(city.getInt("people")?);
    return;
}

int main() {
    work() catch e {
        print(e.message);
    };
    return 0;
}
```

```text output
London
8800000
```

`parseJson` bir [`Result`](/tr/errors/) döndürür, çünkü metin yanlış olabilir. `getString` ve `getInt` bir nesnenin tek bir alanını okur; alan yoksa ya da başka türdeyse hata verir.

saQut [metinlerinde](/tr/strings/) `{` ve `}` iki kez yazılır. Dosyadan ya da ağdan gelen metin olduğu gibi kullanılır.

## Okuma

Başvuruda: [`parseJson`](/tr/json/#parsejson).

Metin JSON standardına uymalıdır: yorum yok, son öğeden sonra virgül yok, bir nesnede aynı ad iki kez yok, bayt sıra işareti (BOM) yok, iç içe en fazla 512 düzey.

Her değerin tipi `Json`'dur. Şu üyeler değerin ne olduğunu sorar ve hiçbiri hata vermez:

Başvuruda: [`Json.isNull`](/tr/json/#jsonisnull), [`Json.isBool`](/tr/json/#jsonisbool), [`Json.isNumber`](/tr/json/#jsonisnumber), [`Json.isString`](/tr/json/#jsonisstring), [`Json.isArray`](/tr/json/#jsonisarray), [`Json.isObject`](/tr/json/#jsonisobject).

Şunlar değerin kendisini verir; tür farklıysa hata döner:

Başvuruda: [`Json.asString`](/tr/json/#jsonasstring), [`Json.asBool`](/tr/json/#jsonasbool), [`Json.asInt`](/tr/json/#jsonasint), [`Json.asLong`](/tr/json/#jsonaslong), [`Json.asDouble`](/tr/json/#jsonasdouble).

`asInt` ve `asLong` yalnız noktasız ve üssüz yazılmış, tipe sığan bir sayıyı kabul eder. Sayı, siz bir tip isteyene kadar metin olarak saklanır; arada yuvarlama olmaz.

Nesne için:

Başvuruda: [`Json.has`](/tr/json/#jsonhas), [`Json.get`](/tr/json/#jsonget).
Başvuruda: [`Json.getString`](/tr/json/#jsongetstring), [`Json.getBool`](/tr/json/#jsongetbool), [`Json.getInt`](/tr/json/#jsongetint), [`Json.getLong`](/tr/json/#jsongetlong), [`Json.getDouble`](/tr/json/#jsongetdouble).
Başvuruda: [`Json.keys`](/tr/json/#jsonkeys).

Liste ya da nesne için:

Başvuruda: [`Json.items`](/tr/json/#jsonitems), [`Json.count`](/tr/json/#jsoncount).

```saqut title="read.sqt"
import { parseJson, Json } from "json";

Result<void> work() {
    let data : Json = parseJson("{{\"big\": 5000000000, \"ratio\": 0.5, \"open\": true, \"note\": null, \"tags\": [\"a\", \"b\"]}}")?;
    print(data.getLong("big")?.toString());
    print(data.getDouble("ratio")?.toString());
    print(data.getBool("open")?.toString());
    print(data.has("missing").toString());

    let note : Json = data.get("note")?;
    print(note.isNull().toString());

    for (const name : string in data.keys()?) {
        print(name);
    }
    let tags : Json = data.get("tags")?;
    print(tags.count()?);
    for (const tag : Json in tags.items()?) {
        print(tag.asString()?);
    }
    return;
}

int main() {
    work() catch e {
        print(e.message);
    };
    return 0;
}
```

```text output
5000000000
0.5
true
false
true
big
ratio
open
note
tags
2
a
b
```

Bir liste farklı türleri birlikte tutabilir:

```saqut title="kinds.sqt"
import { parseJson, Json } from "json";

string kind(value : Json) {
    if (value.isNull()) { return "null"; }
    if (value.isBool()) { return "bool " + (value.asBool() ?? false).toString(); }
    if (value.isNumber()) { return "number " + (value.asDouble() ?? 0.0).toString(); }
    if (value.isString()) { return "string " + (value.asString() ?? ""); }
    if (value.isArray()) { return "array"; }
    if (value.isObject()) { return "object"; }
    return "?";
}

Result<void> work() {
    let list : Json = parseJson("[null, false, 2.5, \"hi\", [], {{}}, 7, 5000000000]")?;
    let items : Json[] = list.items()?;
    for (const item : Json in items) {
        print(kind(item));
    }
    print(items[6].asInt()?);
    print(items[7].asLong()?.toString());
    return;
}

int main() {
    work() catch e {
        print(e.message);
    };
    return 0;
}
```

```text output
null
bool false
number 2.5
string hi
array
object
number 7
number 5e+09
7
5000000000
```

## Yazma

Başvuruda: [`newJsonObject`](/tr/json/#newjsonobject), [`newJsonArray`](/tr/json/#newjsonarray), [`Json.set`](/tr/json/#jsonset), [`Json.push`](/tr/json/#jsonpush), [`Json.setNull`](/tr/json/#jsonsetnull), [`Json.pushNull`](/tr/json/#jsonpushnull), [`Json.toString`](/tr/json/#jsontostring), [`Json.toPrettyString`](/tr/json/#jsontoprettystring).

`set` ve `push`'a verilen değer `Json`, `string`, `int`, `long`, `double` ya da `bool` olur. `Json` kopyalanmaz: sonradan değiştirirseniz onu tutan yerde de değişir.

```saqut title="build.sqt"
import { newJsonObject, newJsonArray, Json } from "json";

Result<void> work() {
    let tags : Json = newJsonArray();
    tags.push("new");
    tags.push(3);
    let many : long = 5000000000;
    tags.push(many);
    tags.push(1.5);
    tags.push(true);
    tags.pushNull();

    let item : Json = newJsonObject();
    item.set("name", "pen");
    item.set("count", 4);
    let weight : long = 12;
    item.set("weight", weight);
    item.set("price", 2.5);
    item.set("sold", false);
    item.setNull("note");
    item.set("tags", tags);
    tags.push(newJsonObject());

    print(item.toString()?);
    print(item.toPrettyString()?);
    return;
}

int main() {
    work() catch e {
        print(e.message);
    };
    return 0;
}
```

```text output
{"name":"pen","count":4,"weight":12,"price":2.5,"sold":false,"note":null,"tags":["new",3,5000000000,1.5,true,null,{}]}
{
  "name": "pen",
  "count": 4,
  "weight": 12,
  "price": 2.5,
  "sold": false,
  "note": null,
  "tags": [
    "new",
    3,
    5000000000,
    1.5,
    true,
    null,
    {}
  ]
}
```

`toString`; UTF-8 olmayan bir metin, sonlu olmayan bir sayı (sonsuz ya da "sayı değil") ve 512'den fazla düzey için hata verir. Kendini içeren bir liste de sonuncuya girer.

## Bir şey yanlışsa

```saqut title="errors.sqt"
import { parseJson, Json } from "json";

void show(text : string) {
    let value : Json = parseJson(text) catch e {
        print(e.message);
        return;
    };
    let age : int = value.getInt("age") catch e {
        print(e.message);
        return;
    };
    print(age);
}

int main() {
    show("{{\"age\": 36}}");
    show("{{\"age\": 36,}}");
    show("{{\"age\": \"36\"}}");
    show("{{\"name\": \"Ada\"}}");
    show("[1]");
    return 0;
}
```

```text output
36
line 1, column 12: expected a name after ',', found '}'
field "age": expected an int, found a string
field "age" is missing
field "age": expected an object, found an array
```

Verideki her yanlışlık ele alabileceğiniz bir hatadır. Bir yanlışlık ise programdadır: nesne olmayan bir değerde `set`, liste olmayan bir değerde `push` çağırmak programı [panik](/tr/errors/) ile durdurur.

```saqut title="wrong.sqt"
import { newJsonArray, Json } from "json";

int main() {
    let list : Json = newJsonArray();
    list.set("name", "Ada");
    return 0;
}
```

```text panic
panic: the JSON value is not of the kind this operation needs at wrong.sqt:5:5
```

## Alıştırma

Nesnelerden oluşan bir listedeki `price` alanlarını toplayın.

<details>
<summary>Cevap</summary>

```saqut title="ans.sqt"
import { parseJson, Json } from "json";

Result<int> total(text : string) {
    let sum : int = 0;
    for (const item : Json in parseJson(text)?.items()?) {
        sum += item.getInt("price")?;
    }
    return sum;
}

int main() {
    print(total("[{{\"price\": 3}}, {{\"price\": 4}}]") ?? -1);
    return 0;
}
```

```text output
7
```

</details>
