---
title: "xml"
description: "XML belgelerini okumak, kurmak ve yazmak."
tableOfContents:
  maxHeadingLevel: 4
---

**XML**, **öğelerden** oluşan bir metin biçimidir. Öğenin `<note>` gibi etiketle yazılan bir adı vardır, `to="Ada"` gibi **öznitelikleri** olabilir ve içinde metin ile başka öğeler tutar. `xml` modülü onu okur ve yazar.

## Başvuru

`parseXml`, `newXmlNode` ve tip adları `"xml"`'den import ister; metotlar istemez.

**Hata tipleri**: her giriş [hatasının](/tr/errors/) `type` değerini söyler.

### parseXml

```saqut signature
Result<XmlNode> parseXml(text : string)
```

Belgenin en dıştaki elemanını verir.

**Parametreler**

- **text** (`string`): XML metni

**Hatalar**: Metin kurallı değildir, DOCTYPE içerir ya da 512'den derindir; ileti satır ve sütunu söyler.

**Hata tipi**: Fazla derin iç içelik için `LimitReached`, öteki durumlar için `InvalidData`.

### XmlNode

```saqut signature
struct XmlNode {
    name : string;
    attributes : XmlAttribute[];
    content : XmlPart[];
}
```

Bir eleman. Yorumlar, işlem komutları ve XML bildirimi saklanmaz.

**Alanlar**

- **name** (`string`): etiket adı
- **attributes** (`XmlAttribute[]`): nitelikleri
- **content** (`XmlPart[]`): sırayla metin ve elemanlar

#### XmlNode.children

```saqut signature
XmlNode[] children()
XmlNode[] children(name : string)
```

Sırayla alt elemanlar, yalnız doğrudan olanlar; `name` verilirse yalnız o addakiler.

**Parametreler**

- **name** (`string`): eleman adı

#### XmlNode.child

```saqut signature
Result<XmlNode> child(name : string)
```

Bu adlı tek alt eleman.

**Parametreler**

- **name** (`string`): eleman adı

**Hatalar**: Hiç yoktur ya da birden çoktur.

**Hata tipi**: Böyle bir çocuk yoksa `NotFound`, birden fazlaysa `InvalidData`.

#### XmlNode.attribute

```saqut signature
opt<string> attribute(name : string)
```

Niteliğin değeri ya da `null`.

**Parametreler**

- **name** (`string`): nitelik adı

#### XmlNode.text

```saqut signature
string text()
```

Elemandaki ve altındaki bütün metin, boşluklar dahil. Kendini içeren ağaçta bitmez.

#### XmlNode.setAttribute

```saqut signature
void setAttribute(
    name : string,
    value : string
)
```

Nitelik ekler ya da değerini değiştirir.

**Parametreler**

- **name** (`string`): nitelik adı
- **value** (`string`): değeri

#### XmlNode.addText

```saqut signature
void addText(text : string)
```

İçeriğin sonuna metin koyar; boş metin eklenmez.

**Parametreler**

- **text** (`string`): metin

#### XmlNode.addChild

```saqut signature
void addChild(child : XmlNode)
```

Sona eleman koyar: kopyası değil kendisi.

**Parametreler**

- **child** (`XmlNode`): eleman

#### XmlNode.toString

```saqut signature
Result<string> toString()
```

Elemanı XML yapar; bildirim ve ek boşluk koymaz.

**Hatalar**: Geçersiz ad ya da karakter, geçersiz UTF-8, yinelenen nitelik ya da 512'den derinlik.

**Hata tipi**: Geçersiz ad ya da karakter, bozuk UTF-8 veya yinelenen öznitelik için `InvalidArgument`, fazla derin iç içelik için `LimitReached`.

### newXmlNode

```saqut signature
XmlNode newXmlNode(name : string)
```

Niteliksiz, içeriksiz eleman. Ad [`XmlNode.toString`](/tr/xml/#xmlnodetostring) sırasında denetlenir.

**Parametreler**

- **name** (`string`): eleman adı

### XmlPart

```saqut signature
struct XmlPart {
    text : string;
    element : opt<XmlNode>;
}
```

İçeriğin bir parçası: alt eleman ya da metin.

**Alanlar**

- **text** (`string`): metin
- **element** (`opt<XmlNode>`): eleman; metinde `null`

### XmlAttribute

```saqut signature
struct XmlAttribute {
    name : string;
    value : string;
}
```

Bir elemanın niteliği.

**Alanlar**

- **name** (`string`): adı
- **value** (`string`): değeri

## İlk örnek

```saqut title="first.sqt"
import { parseXml, XmlNode } from "xml";

Result<void> work() {
    let note : XmlNode = parseXml("<note to=\"Ada\"><body>See you</body></note>")?;
    print(note.name);
    print(note.attribute("to") ?? "nobody");
    print(note.child("body")?.text());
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
note
Ada
See you
```

`parseXml` en dıştaki öğeyi verir. Öznitelik yoksa `attribute` `null` döndürür, `??` onun yerine başka bir değer koyar. `child` bu addaki tek iç öğeyi bulur.

## Okuma

```saqut title="walk.sqt"
import { parseXml, XmlNode, XmlPart, XmlAttribute } from "xml";

Result<void> work() {
    let list : XmlNode = parseXml("<list a=\"1\" b=\"2\">one <item>two</item> three <!-- hidden --><item>four</item><other/></list>")?;
    print(list.children().length);
    print(list.children("item").length);
    print(list.text());
    for (const pair : XmlAttribute in list.attributes) {
        print(pair.name + "=" + pair.value);
    }
    for (const part : XmlPart in list.content) {
        let element : XmlNode = part.element else {
            print("text: " + part.text);
            continue;
        };
        print("element: " + element.name);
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
3
2
one two three four
a=1
b=2
text: one 
element: item
text:  three 
element: item
element: other
```

## Kurma ve yazma

`toString` `<` ve `&` gibi karakterleri XML karşılıklarıyla değiştirir; metni olduğu gibi yazarsınız.

```saqut title="build.sqt"
import { newXmlNode, XmlNode } from "xml";

Result<void> work() {
    let book : XmlNode = newXmlNode("book");
    book.setAttribute("id", "1");
    book.setAttribute("id", "2");
    let title : XmlNode = newXmlNode("title");
    title.addText("Cats & <dogs>");
    book.addChild(title);
    print(book.toString()?);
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
<book id="2"><title>Cats &amp; &lt;dogs&gt;</title></book>
```

## Bir şey yanlışsa

**DOCTYPE** (belgenin kurallarını ve kısaltmalarını tanımlayan bölüm) kabul edilmez. Böylece bir belge başka dosyaları okuyamaz ve sınırsız büyüyemez. İsim alanları (`a:b`) sıradan adlardır. Öğeler en fazla 512 düzey iç içe olabilir, girdi UTF-8'dir.

```saqut title="errors.sqt"
import { parseXml, newXmlNode, XmlNode } from "xml";

void show(text : string) {
    let root : XmlNode = parseXml(text) catch e {
        print(e.message);
        return;
    };
    let item : XmlNode = root.child("item") catch e {
        print(e.message);
        return;
    };
    print(item.text());
}

int main() {
    show("<a><item>ok</item></a>");
    show("<a><item></a>");
    show("<a/>");
    show("<a><item/><item/></a>");
    show("<!DOCTYPE a><a/>");
    let wrong : XmlNode = newXmlNode("two words");
    let text : string = wrong.toString() catch e {
        print(e.message);
        return 0;
    };
    print(text);
    return 0;
}
```

```text output
ok
line 1, column 10: expected </item>, found </a> (<item> starts at line 1, column 4)
expected one child <item> of <a>, found none
expected one child <item> of <a>, found 2
line 1, column 1: expected the root element, found a DOCTYPE (DTDs and entity definitions are not supported)
toString: expected an XML name, found "two words"
```

## Alıştırma

`item` öğelerinin `price` özniteliklerini toplayın.

<details>
<summary>Cevap</summary>

```saqut title="ans.sqt"
import { parseXml, XmlNode } from "xml";

Result<int> total(text : string) {
    let sum : int = 0;
    for (const item : XmlNode in parseXml(text)?.children("item")) {
        sum += int.parse(item.attribute("price") ?? "0")?;
    }
    return sum;
}

int main() {
    print(total("<cart><item price=\"3\"/><item price=\"4\"/></cart>") ?? -1);
    return 0;
}
```

```text output
7
```

</details>
