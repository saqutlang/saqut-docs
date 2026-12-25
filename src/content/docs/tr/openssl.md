---
title: "openssl"
description: "OpenSSL ile özet, HMAC ve güvenli rastgele bayt."
tableOfContents:
  maxHeadingLevel: 4
---

**Özet** (digest), herhangi uzunlukta bayttan hesaplanan sabit boyutlu kısa bir değerdir; veride küçük bir değişiklik bambaşka bir özet verir. `openssl` modülü özet ve HMAC'i OpenSSL kütüphanesiyle hesaplar ve güvenli rastgele bayt üretir. Şifreleme ve TLS yoktur.

## Bu modül mü, `hash` mi?

[`hash`](/tr/hash/) modülü SHA-256, SHA-512 ve HMAC'i saQut'un kendisinde hesaplar ve kütüphane istemez. **Bir nedeniniz yoksa `hash` kullanın.** `openssl`'i şu durumlarda seçin:

- büyük veri özetliyorsanız ve hız önemliyse,
- SHA-3 gerekiyorsa,
- anahtar, belirteç ya da tuz için güvenli rastgele bayt gerekiyorsa,
- OpenSSL'in kendisini kullanmanız şartsa, örneğin FIPS kurulumunda.

## Başvuru

Her ad için `"openssl"` modülünden import gerekir; metotlar istemez.

### sha256

```saqut signature
Result<byte[]> sha256(data : byte[])
```

SHA-256, olağan seçim.

**Parametreler**

- **data** (`byte[]`): özetlenecek baytlar

**Dönüş**: 32 baytlık özet.

**Hatalar**: Kurulu kütüphane algoritmayı çalıştırmıyor ya da başarısız oluyor.

**Hata tipi**: Bulunmayan algoritma için `Unsupported`, ötekilerde `Other`.

### sha512

```saqut signature
Result<byte[]> sha512(data : byte[])
```

SHA-512.

**Parametreler**

- **data** (`byte[]`): özetlenecek baytlar

**Dönüş**: 64 baytlık özet.

**Hatalar**: Kurulu kütüphane algoritmayı çalıştırmıyor ya da başarısız oluyor.

**Hata tipi**: Bulunmayan algoritma için `Unsupported`, ötekilerde `Other`.

### md5

```saqut signature
Result<byte[]> md5(data : byte[])
```

MD5, yalnız eski dosya biçimleri için; hiçbir şeyi korumaz.

**Parametreler**

- **data** (`byte[]`): özetlenecek baytlar

**Dönüş**: 16 baytlık özet.

**Hatalar**: Kurulu kütüphane algoritmayı çalıştırmıyor ya da başarısız oluyor.

**Hata tipi**: Bulunmayan algoritma için `Unsupported`, ötekilerde `Other`.

### sha3_256

```saqut signature
Result<byte[]> sha3_256(data : byte[])
```

SHA3-256.

**Parametreler**

- **data** (`byte[]`): özetlenecek baytlar

**Dönüş**: 32 baytlık özet.

**Hatalar**: Kurulu kütüphane algoritmayı çalıştırmıyor ya da başarısız oluyor.

**Hata tipi**: Bulunmayan algoritma için `Unsupported`, ötekilerde `Other`.

### digest

```saqut signature
Result<byte[]> digest(
    algorithm : Algorithm,
    data : byte[]
)
```

Seçtiğiniz algoritmayla özet.

**Parametreler**

- **algorithm** (`Algorithm`): hangi özet
- **data** (`byte[]`): özetlenecek baytlar

**Dönüş**: özet.

**Hatalar**: Kurulu kütüphane algoritmayı çalıştırmıyor ya da başarısız oluyor.

**Hata tipi**: Bulunmayan algoritma için `Unsupported`, ötekilerde `Other`.

### hmacSha256

```saqut signature
Result<byte[]> hmacSha256(
    key : byte[],
    data : byte[]
)
```

**HMAC**: yalnız aynı anahtara sahip olanın hesaplayabildiği özet. İletiyi kimin gönderdiğini ve değişmediğini gösterir.

**Parametreler**

- **key** (`byte[]`): gizli anahtar
- **data** (`byte[]`): ileti

**Dönüş**: 32 baytlık kod.

**Hatalar**: Kütüphane başarısız olur.

**Hata tipi**: `Other`.

### secureBytes

```saqut signature
Result<byte[]> secureBytes(count : int)
```

Tahmin edilemeyen rastgele baytlar; anahtar, belirteç ve tuz için.

**Parametreler**

- **count** (`int`): kaç bayt

**Dönüş**: baytlar.

**Hatalar**: `count` eksi ya da kütüphane başarısız.

**Hata tipi**: Eksi `count` için `InvalidArgument`, ötekilerde `Other`.

### newHasher

```saqut signature
Result<Hasher> newHasher(
    algorithm : Algorithm
)
```

Parça parça gelen veri için bir özet başlatır.

**Parametreler**

- **algorithm** (`Algorithm`): hangi özet

**Dönüş**: bir [`Hasher`](/tr/openssl/#hasher).

**Hatalar**: Kurulu kütüphane algoritmayı çalıştırmıyor ya da başarısız oluyor.

**Hata tipi**: Bulunmayan algoritma için `Unsupported`, ötekilerde `Other`.

### Hasher

```saqut signature
class Hasher {}
```

Hesaplanmakta olan özet. `newHasher` üretir.

#### Hasher.update

```saqut signature
Result<void> update(data : byte[])
```

Sıradaki parçayı ekler.

**Parametreler**

- **data** (`byte[]`): parça

**Hatalar**: Hasher bitirilmiş ya da kapatılmış, veya kütüphane başarısız.

**Hata tipi**: `Closed` ya da `Other`.

#### Hasher.finish

```saqut signature
Result<byte[]> finish()
```

Eklenen her şeyin özetini verir ve hasher'ı kapatır.

**Dönüş**: özet.

**Hatalar**: Hasher bitirilmiş ya da kapatılmış, veya kütüphane başarısız.

**Hata tipi**: `Closed` ya da `Other`.

#### Hasher.close

```saqut signature
void close()
```

Özet almadan hasher'ı bırakır. İkinci çağrı bir şey yapmaz.

### Algorithm

```saqut signature
enum Algorithm {
    Sha256,
    Sha512,
    Md5,
    Sha3_256
}
```

Hesaplanacak özet.

**Değerler**

- **Sha256**: SHA-256
- **Sha512**: SHA-512
- **Md5**: MD5, yalnız eski biçimler
- **Sha3_256**: SHA3-256

## İlk örnek

`hexEncode` baytları okunur metne çevirir.

```saqut title="digest.sqt"
import { sha256 } from "openssl";
import { hexEncode } from "encoding";

int main() {
    let digest : byte[] = sha256("abc" as byte[]) catch e {
        print(e.message);
        return 1;
    };
    print(hexEncode(digest).slice(0, 16));
    return 0;
}
```

```text output
ba7816bf8f01cfea
```

## Parça parça veri

Parçalar, bütünle aynı özeti verir.

```saqut title="pieces.sqt"
import { newHasher, sha256, Hasher, Algorithm } from "openssl";
import { hexEncode } from "encoding";

Result<void> work() {
    let hasher : Hasher = newHasher(Algorithm.Sha256)?;
    hasher.update("a" as byte[])?;
    hasher.update("bc" as byte[])?;
    let pieces : string = hexEncode(hasher.finish()?);
    let whole : string = hexEncode(sha256("abc" as byte[])?);
    print(pieces == whole);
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
true
```

## Kütüphane bulunamazsa

Modül `libcrypto.so.3` kütüphanesini program başlarken arar; yalnız modülü import eden programlarda. Sırayla bakılan yerler:

1. sistemin kütüphane yerleri,
2. programınızın klasörü ve onun `lib/` klasörü,
3. saQut paketinin içinden gelen kopya (yalnız `saqut run`).

Hiçbirinde yoksa program başlamaz; ileti kütüphaneyi ve denenen her yeri yazar.

`saqut build` paketin içine bakmaz. Programın neye ihtiyaç duyduğunu yazar; o kütüphane programı çalıştıran bilgisayarda kurulu olmalı ya da programın yanına veya yanındaki `lib/` klasörüne konmalıdır.

OpenSSL 4 (`libcrypto.so.4`) de kabul edilir.
