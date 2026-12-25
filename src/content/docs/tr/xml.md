---
title: "xml"
description: "XML belgelerini okumak, kurmak ve yazmak."
---

**XML**, **öğelerden** oluşan bir metin biçimidir. Öğenin `<note>` gibi etiketle yazılan bir adı vardır, `to="Ada"` gibi **öznitelikleri** olabilir ve içinde metin ile başka öğeler tutar. `xml` modülü onu okur ve yazar.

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

- `Result<XmlNode> parseXml(text : string)`<br />en dıştaki öğe; hata satırı, sütunu ve ne beklendiğini söyler

`XmlNode` üyeleri:

- `XmlNode[] children()`<br />iç öğeler, sırayla
- `XmlNode[] children(name : string)`<br />bu ada sahip olanlar; yalnız doğrudan çocuklar, daha derindekiler değil
- `Result<XmlNode> child(name : string)`<br />bu addan tam bir çocuk; hiç olmaması ve birkaç tane olması hatadır
- `opt<string> attribute(name : string)`<br />özniteliğin değeri ya da `null`
- `string text()`<br />öğenin ve altındakilerin bütün metni, boşluklar dahil

Alanlarını doğrudan okuyabileceğiniz tipler:

- `struct XmlNode { name : string; attributes : XmlAttribute[]; content : XmlPart[]; }`
- `struct XmlAttribute { name : string; value : string; }`
- `struct XmlPart { text : string; element : opt<XmlNode>; }`<br />içeriğin bir parçası: bir çocuk öğe ya da bir metin parçası (o zaman `element` `null`'dır)

Yorumlar saklanmaz.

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

- `XmlNode newXmlNode(name : string)`<br />içi boş bir öğe
- `void setAttribute(name : string, value : string)`<br />öznitelik ekler ya da değerini değiştirir
- `void addText(text : string)`<br />içeriğin sonuna metin
- `void addChild(child : XmlNode)`<br />sona bir öğe; kopyası değil, öğenin kendisi
- `Result<string> toString()`<br />öğenin XML metni, fazladan boşluk olmadan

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
