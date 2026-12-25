---
title: "encoding, utf8 ve latin1"
description: "Metni bayta, baytı metne çevirin."
tableOfContents:
  maxHeadingLevel: 4
---

Dosyalar ve akışlar bayt taşır. **Kodlama**, hangi baytların hangi harfe karşılık geldiğini söyler.

Arkanızdan bir çeviri yapılmaz: kodlamayı siz seçer, siz çağırırsınız.

## Başvuru

`encode` ve `decode` `"utf8"` ya da `"latin1"`'den import edilir; adları aynıdır.
Bu adlar `"encoding"`'den import ister.

**Hata tipleri**: her giriş [hatasının](/tr/errors/) `type` değerini söyler.

### encode

```saqut signature
byte[] encode(text : string)
byte[] encode(text : string)
```

Metni bayta çevirir.

**Parametreler**

- **text** (`string`): metin

**Hatalar**: `latin1`, Latin-1'de olmayan U+00FF üstü harfte panik verir.

### decode

```saqut signature
Result<string> decode(data : byte[])
Result<string> decode(data : byte[])
```

Baytları metne çevirir.

**Parametreler**

- **data** (`byte[]`): baytlar

**Hatalar**: `utf8`: baytlar geçerli UTF-8 değildir; ileti yerini söyler. `latin1` her baytı kabul eder.

**Hata tipi**: `InvalidData`.

### base64Encode

```saqut signature
string base64Encode(data : byte[])
```

Baytları base64 (harf, rakam, `+`, `/`, `=`) olarak yazar; satır sonu koymaz.

**Parametreler**

- **data** (`byte[]`): baytlar

### base64Decode

```saqut signature
Result<byte[]> base64Decode(text : string)
```

Dolgulu base64'ü bayta çevirir.

**Parametreler**

- **text** (`string`): metin

**Hatalar**: Boşluk, satır sonu, yanlış uzunluk ya da dolgu veya başka karakter.

**Hata tipi**: `InvalidData`.

### base64UrlEncode

```saqut signature
string base64UrlEncode(data : byte[])
```

Adres ve dosya adları için biçim: `-` ve `_`, `=` yok.

**Parametreler**

- **data** (`byte[]`): baytlar

### base64UrlDecode

```saqut signature
Result<byte[]> base64UrlDecode(
    text : string
)
```

O biçimi `=` ile ya da `=` olmadan okur.

**Parametreler**

- **text** (`string`): metin

**Hatalar**: [`base64Decode`](/tr/encoding/#base64decode) kadar katıdır.

**Hata tipi**: `InvalidData`.

### hexEncode

```saqut signature
string hexEncode(data : byte[])
```

Her bayt için iki küçük harfli onaltılık rakam.

**Parametreler**

- **data** (`byte[]`): baytlar

### hexDecode

```saqut signature
Result<byte[]> hexDecode(text : string)
```

Onaltılık rakam çiftlerini bayta çevirir.

**Parametreler**

- **text** (`string`): metin

**Hatalar**: Tek sayıda rakam ya da başka karakter; boşluk ve `0x` de.

**Hata tipi**: `InvalidData`.

### urlEncode

```saqut signature
string urlEncode(text : string)
```

Web adresinin bir parçası için metin; boşluk `%20` olur.

**Parametreler**

- **text** (`string`): metin

### urlDecode

```saqut signature
Result<string> urlDecode(text : string)
```

`%XX`'leri bayta çevirir; `+`, `+` kalır.

**Parametreler**

- **text** (`string`): metin

**Hatalar**: İki onaltılık rakamı olmayan `%` ya da UTF-8 olmayan sonuç.

**Hata tipi**: `InvalidData`.

### htmlEscape

```saqut signature
string htmlEscape(text : string)
```

`& < > " '` karakterlerini web sayfasının metin olarak göstereceği biçime çevirir.

**Parametreler**

- **text** (`string`): metin

### htmlUnescape

```saqut signature
string htmlUnescape(text : string)
```

Tersi; `&#39;` gibi sayısal başvurular da. Bilinmeyen adlar aynen kalır.

**Parametreler**

- **text** (`string`): metin

## İlk örnek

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
