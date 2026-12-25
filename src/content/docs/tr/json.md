---
title: "json"
description: "Veri için yaygın bir metin biçimi olan JSON'u okumak ve yazmak."
---

**JSON**, birçok programın veri alışverişinde kullandığı bir metin biçimidir. İçinde sayılar, metinler, `true`, `false`, `null`, `[...]` listeleri ve `{...}` nesneleri bulunur; nesne, adlandırılmış değerlerin listesidir. `json` modülü metni bir `Json` değerine okur ve yeniden metne yazar.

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

- `Result<Json> parseJson(text : string)`<br />metnin tamamını tek bir değer yapar; hata satırı ve sütunu söyler

Metin JSON standardına uymalıdır: yorum yok, son öğeden sonra virgül yok, bir nesnede aynı ad iki kez yok, bayt sıra işareti (BOM) yok, iç içe en fazla 512 düzey.

Her değerin tipi `Json`'dur. Şu üyeler değerin ne olduğunu sorar ve hiçbiri hata vermez:

- `bool isNull()`, `bool isBool()`, `bool isNumber()`, `bool isString()`, `bool isArray()`, `bool isObject()`

Şunlar değerin kendisini verir; tür farklıysa hata döner:

- `Result<string> asString()`, `Result<bool> asBool()`, `Result<int> asInt()`, `Result<long> asLong()`, `Result<double> asDouble()`

`asInt` ve `asLong` yalnız noktasız ve üssüz yazılmış, tipe sığan bir sayıyı kabul eder. Sayı, siz bir tip isteyene kadar metin olarak saklanır; arada yuvarlama olmaz.

Nesne için:

- `bool has(name : string)`<br />bu adda bir alan var mı; nesne olmayan değerde `false`
- `Result<Json> get(name : string)`<br />bir alanın değeri
- `getString`, `getBool`, `getInt`, `getLong`, `getDouble`, hepsi `(name : string)` alır<br />`get` ve ilgili `as...` tek adımda
- `Result<string[]> keys()`<br />adlar, okundukları ya da eklendikleri sırayla

Liste ya da nesne için:

- `Result<Json[]> items()`<br />listenin değerleri; listenin kendi dizisidir, `push` onda da görünür
- `Result<int> count()`<br />öğe ya da alan sayısı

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

- `Json newJsonObject()`, `Json newJsonArray()`<br />boş bir nesne ya da liste
- `void set(name : string, value)`<br />nesneye alan koyar ya da var olanı değiştirir
- `void push(value)`<br />listenin sonuna ekler
- `void setNull(name : string)`, `void pushNull()`<br />aynısı `null` ile
- `Result<string> toString()`<br />değeri boşluksuz JSON olarak verir
- `Result<string> toPrettyString()`<br />her alan ya da öğe ayrı satırda, iki boşluk girintiyle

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
