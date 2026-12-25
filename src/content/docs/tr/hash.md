---
title: "hash"
description: "Sağlama toplamları, özetler ve ileti doğrulama kodları."
---

**Özet işlevi** (hash), ne kadar uzun olursa olsun baytları sabit boyutlu kısa bir değere çevirir; bu değere özet (digest) denir. Aynı baytlar her zaman aynı özeti verir, küçük bir değişiklik bambaşka bir özet verir. `hash` modülünde bu işlevler vardır.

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

| İşlev | Sonuç | Nerede |
|---|---|---|
| `uint crc32(data : byte[])` | 32 bitlik sayı | kazara bozulmayı bulmak (zlib, gzip, PNG) |
| `ulong fnv1a(data : byte[])` | 64 bitlik sayı | karma tablolar |
| `byte[] md5(data : byte[])` | 16 bayt | yalnız eski biçimler |
| `byte[] sha1(data : byte[])` | 20 bayt | yalnız eski biçimler |
| `byte[] sha256(data : byte[])` | 32 bayt | olağan seçim |
| `byte[] sha512(data : byte[])` | 64 bayt | |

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

- `struct Sha256`
- `Sha256 newSha256()`<br />boş bir SHA-256
- `void update(data : byte[])`<br />sıradaki baytları ekler
- `byte[] digest()`<br />o ana kadar eklenen her şeyin özeti; sonra eklemeye devam edebilirsiniz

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

- `byte[] hmacSha256(key : byte[], data : byte[])`<br />32 bayt
- `byte[] hmacSha512(key : byte[], data : byte[])`<br />64 bayt
- `bool constantTimeEquals(a : byte[], b : byte[])`<br />baytlar aynı mı; süre farkın nerede olduğuna bağlı değildir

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
