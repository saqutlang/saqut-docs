---
title: "hash"
description: "Sağlama toplamları, özetler ve ileti doğrulama kodları."
tableOfContents:
  maxHeadingLevel: 4
---

**Özet işlevi** (hash), ne kadar uzun olursa olsun baytları sabit boyutlu kısa bir değere çevirir; bu değere özet (digest) denir. Aynı baytlar her zaman aynı özeti verir, küçük bir değişiklik bambaşka bir özet verir. `hash` modülünde bu işlevler vardır.

## Başvuru

Her ad `"hash"`'ten import ister; metotlar istemez.

### sha256

```saqut signature
byte[] sha256(data : byte[])
```

32 baytlık SHA-256 özeti; olağan seçim.

**Parametreler**

- **data** (`byte[]`): özetlenecek baytlar

### sha512

```saqut signature
byte[] sha512(data : byte[])
```

64 baytlık SHA-512 özeti.

**Parametreler**

- **data** (`byte[]`): özetlenecek baytlar

### hmacSha256

```saqut signature
byte[] hmacSha256(
    key : byte[],
    data : byte[]
)
```

Verinin anahtarla 32 baytlık HMAC-SHA-256'sı.

**Parametreler**

- **key** (`byte[]`): gizli anahtar
- **data** (`byte[]`): ileti

### hmacSha512

```saqut signature
byte[] hmacSha512(
    key : byte[],
    data : byte[]
)
```

Verinin anahtarla 64 baytlık HMAC-SHA-512'si.

**Parametreler**

- **key** (`byte[]`): gizli anahtar
- **data** (`byte[]`): ileti

### constantTimeEquals

```saqut signature
bool constantTimeEquals(
    a : byte[],
    b : byte[]
)
```

İki bayt dizisinin eşit olup olmadığını söyler; süre farkın yerine bağlı değildir. Uzunluk farklıysa hemen `false`.

**Parametreler**

- **a** (`byte[]`): birinci
- **b** (`byte[]`): ikinci

### newSha256

```saqut signature
Sha256 newSha256()
```

Boş bir SHA-256.

### Sha256 struct

```saqut signature
struct Sha256 {
    state : uint[];
    constants : uint[];
    words : uint[];
    block : byte[];
    filled : int;
    total : ulong;
}
```

Parça parça beslenen SHA-256; belleğe sığmayan veri için.

**Alanlar**

- **state** (`uint[]`): modülün kendi alanı; değiştirmeyin
- **constants** (`uint[]`): modülün kendi alanı; değiştirmeyin
- **words** (`uint[]`): modülün kendi alanı; değiştirmeyin
- **block** (`byte[]`): modülün kendi alanı; değiştirmeyin
- **filled** (`int`): modülün kendi alanı; değiştirmeyin
- **total** (`ulong`): modülün kendi alanı; değiştirmeyin

#### Sha256.update

```saqut signature
void update(data : byte[])
```

Sıradaki baytları ekler; diziyi sonra değiştirebilirsiniz.

**Parametreler**

- **data** (`byte[]`): özetlenecek baytlar

#### Sha256.digest

```saqut signature
byte[] digest()
```

O ana kadar eklenenlerin 32 baytlık özeti; sonra eklemeye devam edilebilir.

### crc32

```saqut signature
uint crc32(data : byte[])
```

zlib, gzip ve PNG'nin CRC-32'si: kaza bozulmasını bulur, kasıtlı değişikliği değil.

**Parametreler**

- **data** (`byte[]`): özetlenecek baytlar

### fnv1a

```saqut signature
ulong fnv1a(data : byte[])
```

Karma tabloları için hızlı 64 bitlik özet; güvenlik için değil.

**Parametreler**

- **data** (`byte[]`): özetlenecek baytlar

### md5

```saqut signature
byte[] md5(data : byte[])
```

16 baytlık özet, yalnız eski biçimler için: çakışma üretmek kolaydır.

**Parametreler**

- **data** (`byte[]`): özetlenecek baytlar

### sha1

```saqut signature
byte[] sha1(data : byte[])
```

20 baytlık özet, yalnız eski biçimler için: çakışma üretilebilir.

**Parametreler**

- **data** (`byte[]`): özetlenecek baytlar

## İlk örnek

```saqut title="first.sqt"
import { sha256 } from "hash";
import { hexEncode } from "encoding";

int main() {
    let data : byte[] = "hello" as byte[];
    print(hexEncode(sha256(data)));
    return 0;
}
```

```text output
2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824
```

`"hello" as byte[]` metnin baytlarını verir. [`hexEncode`](/tr/encoding/) özetin 32 baytını harf ve rakamlarla yazar.

## Hangisi

`crc32`, `fnv1a`, `md5` ve `sha1` sizi kandırmak isteyen birine karşı korumaz.

**Parolaları düz özet olarak saklamayın**, SHA-256 ile bile. Bu işlevler hızlı olmak üzere yapılmıştır; parola tahmin etmek de hızlı olur.

```saqut title="all.sqt"
import { crc32, fnv1a, md5, sha1, sha512 } from "hash";
import { hexEncode } from "encoding";

int main() {
    let data : byte[] = "hello" as byte[];
    print(crc32(data) as<hexadecimal> string);
    print(fnv1a(data) as<hexadecimal> string);
    print(hexEncode(md5(data)));
    print(hexEncode(sha1(data)));
    print(hexEncode(sha512(data)).length);
    return 0;
}
```

```text output
3610a686
a430d84680aabd0b
5d41402abc4b2a76b9719d911017c592
aaf4c61ddcc5e8a2dabede0f3b482cd9aea9434d
128
```

## Büyük veri, parça parça

```saqut title="pieces.sqt"
import { sha256, newSha256, Sha256 } from "hash";
import { hexEncode } from "encoding";

int main() {
    let hash : Sha256 = newSha256();
    hash.update("hel" as byte[]);
    hash.update("lo" as byte[]);
    print(hexEncode(hash.digest()) == hexEncode(sha256("hello" as byte[])));
    hash.update("!" as byte[]);
    print(hexEncode(hash.digest()) == hexEncode(sha256("hello!" as byte[])));
    return 0;
}
```

```text output
true
true
```

Depodaki `examples/sha256sum.sqt`, blok blok okunan dosyaların özetini böyle alır.

## Kimin gönderdiğini kanıtlamak: HMAC

**HMAC**, gizli bir anahtarla yapılan özettir. Anahtarı bilen, iletinin anahtara sahip biri tarafından üretildiğini ve değişmediğini denetleyebilir.

Bu kodları `constantTimeEquals` ile karşılaştırın. Sıradan karşılaştırma ilk farkta durur ve geçen süre saldırgana ne kadarının doğru olduğunu söyleyebilir. Anahtarları [`secureBytes`](/tr/random/) ile üretin.

```saqut title="mac.sqt"
import { hmacSha256, hmacSha512, constantTimeEquals } from "hash";
import { hexEncode } from "encoding";

int main() {
    let key : byte[] = "secret key" as byte[];
    let message : byte[] = "pay 10" as byte[];
    let tag : byte[] = hmacSha256(key, message);
    print(hexEncode(tag));
    print(hexEncode(hmacSha512(key, message)).length);

    print(constantTimeEquals(tag, hmacSha256(key, message)).toString());
    print(constantTimeEquals(tag, hmacSha256(key, "pay 1000" as byte[])).toString());
    return 0;
}
```

```text output
3e4423534fe7dfb4cf8ef730e51d674942c8e8ea9cbccc0eef9838df0c19569a
128
true
false
```

## Alıştırma

Aynı metnin aynı SHA-256'yı verdiğini, tek bir harf değişince sonucun değiştiğini gösterin.

<details>
<summary>Cevap</summary>

```saqut title="ans.sqt"
import { sha256 } from "hash";
import { hexEncode } from "encoding";

int main() {
    let first : string = hexEncode(sha256("saQut" as byte[]));
    let second : string = hexEncode(sha256("saQut" as byte[]));
    let other : string = hexEncode(sha256("saqut" as byte[]));
    print((first == second).toString());
    print((first == other).toString());
    return 0;
}
```

```text output
true
false
```

</details>
