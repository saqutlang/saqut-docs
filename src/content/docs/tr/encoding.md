---
title: "encoding, utf8 ve latin1"
description: "Metni bayta, baytı metne çevirin."
---

Dosyalar ve akışlar bayt taşır. **Kodlama**, hangi baytların hangi harfe karşılık geldiğini söyler. İki modülde de aynı iki fonksiyon vardır:

- `byte[] encode(text : string)`<br />metinden bayta
- `Result<string> decode(data : byte[])`<br />bayttan metne; baytlar geçerli değilse hata

Arkanızdan bir çeviri yapılmaz: kodlamayı siz seçer, siz çağırırsınız.

```saqut title="use.sqt"
import { encode, decode } from "utf8";
import { encode as toLatin1, decode as fromLatin1 } from "latin1";

int main() {
    let bytes : byte[] = encode("kuş");
    print(bytes.length);
    print(decode(bytes) ?? "invalid");

    let other : byte[] = toLatin1("abc");
    print(fromLatin1(other) ?? "invalid");
    return 0;
}
```

```text output
4
kuş
abc
```

`text as byte[]` ve `bytes as string` dönüşümleri bugün de vardır. `bytes as string` hiçbir şeyi denetlemez; `utf8` `decode` geçersiz girdiyi bildirir.

## Baytlar hatalıysa

`utf8` `decode` sorunun nerede başladığını söyler (baytlar 0'dan sayılır). Latin-1'de yalnız 256 harf vardır: onda olmayan bir harfte `encode` programı panic ile durdurur.

```saqut title="bad.sqt"
import { decode } from "utf8";

int main() {
    let text : string = decode([104 as byte, 255 as byte]) catch e {
        print(e.message);
        yield "";
    };
    return 0;
}
```

```text output
invalid UTF-8 at byte 1
```

```saqut title="panic.sqt"
import { encode } from "latin1";

int main() {
    let data : byte[] = encode("kuş");
    return 0;
}
```

```text panic
panic: character does not fit in Latin-1
```

## encoding modülü: base64, hex, URL ve HTML

Bazen baytların ya da metnin yalnız belirli karakterlere izin verilen bir yere gitmesi gerekir. `encoding` modülü biçimler arasında çevirir.

| İmza | Ne verir |
|---|---|
| `string base64Encode(data : byte[])` | **base64**: baytlar harf, rakam, `+`, `/` ve `=` ile yazılır |
| `Result<byte[]> base64Decode(text : string)` | baytlara geri; boşluk, satır sonu ve yanlış dolgu hatadır |
| `string base64UrlEncode(data : byte[])` | adres ve dosya adı biçimi: `-` ve `_`, `=` yok |
| `Result<byte[]> base64UrlDecode(text : string)` | baytlara geri, `=` olsa da olmasa da |
| `string hexEncode(data : byte[])` | her bayt için iki küçük harfli onaltılık rakam |
| `Result<byte[]> hexDecode(text : string)` | baytlara geri; tek sayıda rakam ya da başka bir karakter hatadır |
| `string urlEncode(text : string)` | web adresinin bir parçası için metin; boşluk `%20` olur |
| `Result<string> urlDecode(text : string)` | metne geri; `+` `+` olarak kalır |
| `string htmlEscape(text : string)` | `& < > " '` web sayfasında metin olarak görünecek biçimde yazılır |
| `string htmlUnescape(text : string)` | tersi; bilinmeyen adlar olduğu gibi kalır |

```saqut title="base.sqt"
import { base64Encode, base64Decode, base64UrlEncode, base64UrlDecode, hexEncode, hexDecode } from "encoding";

Result<void> work() {
    let data : byte[] = [251, 255, 0];
    print(base64Encode(data));
    print(base64UrlEncode(data));
    print(base64Decode("+/8A")?.toString());
    print(base64UrlDecode("-_8A")?.toString());
    print(hexEncode(data));
    print(hexDecode("FBff00")?.toString());
    hexDecode("abc")?;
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
+/8A
-_8A
[251, 255, 0]
[251, 255, 0]
fbff00
[251, 255, 0]
hexDecode: wrong length, one digit is left over at byte 2
```

```saqut title="web.sqt"
import { urlEncode, urlDecode, htmlEscape, htmlUnescape } from "encoding";

Result<void> work() {
    print(urlEncode("tea & milk"));
    print(urlDecode("tea%20%26%20milk")?);
    print(htmlEscape("<a href=\"x\">A & B</a>"));
    print(htmlUnescape("&lt;b&gt; &#x41; &unknown;"));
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
tea%20%26%20milk
tea & milk
&lt;a href=&quot;x&quot;&gt;A &amp; B&lt;/a&gt;
<b> A &unknown;
```
