---
title: "zlib"
description: "Baytları ve .gz dosyalarını sıkıştırma."
tableOfContents:
  maxHeadingLevel: 4
---

**Sıkıştırma**, aynı veriyi daha az baytla yazar; daha az yer tutar ve daha hızlı gider. `zlib` modülü bayt dizilerini sıkıştırır ve `gzip` programının ürettiği türden `.gz` dosyalarını okuyup yazar.

## Başvuru

Her ad için `"zlib"` modülünden import gerekir; metotlar istemez.

### compress

```saqut signature
byte[] compress(data : byte[])
byte[] compress(data : byte[], level : int)
```

Baytları zlib biçiminde sıkıştırır. -1 ile 9 dışındaki düzey en yakın uca çekilir.

**Parametreler**

- **data** (`byte[]`): baytlar
- **level** (`int`): 0 (sıkıştırma yok) ile 9 (en küçük) arası; -1 olağan düzey

**Dönüş**: sıkıştırılmış baytlar. Yalnız bellek biterse panikle başarısız olur.

### decompress

```saqut signature
Result<byte[]> decompress(
    data : byte[],
    maxSize : int
)
```

`compress`'in ürettiğini açar. Küçük bir veri belleği doldurmasın diye `maxSize` bayttan fazlasını asla vermez.

**Parametreler**

- **data** (`byte[]`): sıkıştırılmış baytlar
- **maxSize** (`int`): kabul ettiğiniz en büyük sonuç

**Dönüş**: asıl baytlar.

**Hatalar**: Veri bozuk, kesik ya da ardında başka baytlar var; sonuç `maxSize`'dan büyük ya da `maxSize` eksi.

**Hata tipi**: Bozuk veride `InvalidData`, fazla büyük sonuçta `LimitReached`, eksi `maxSize`'da `InvalidArgument`.

### openGzWriter

```saqut signature
Result<GzWriter> openGzWriter(path : string)
Result<GzWriter> openGzWriter(
    path : string,
    level : int
)
```

Bir `.gz` dosyası oluşturur ya da var olanın yerine yazar.

**Parametreler**

- **path** (`string`): dosya
- **level** (`int`): 0 (sıkıştırma yok) ile 9 (en küçük) arası; -1 olağan düzey

**Dönüş**: bir [`GzWriter`](/tr/zlib/#gzwriter).

**Hatalar**: Klasör yok, dosya yazılamıyor, yolda sıfır bayt var ya da `level` -1 ile 9 dışında.

**Hata tipi**: Klasör yoksa `NotFound`, hatalı yol ya da düzeyde `InvalidArgument`, ötekilerde `Other`.

### openGzReader

```saqut signature
Result<GzReader> openGzReader(path : string)
```

Bir `.gz` dosyasını okumak için açar.

**Parametreler**

- **path** (`string`): dosya

**Dönüş**: bir [`GzReader`](/tr/zlib/#gzreader).

**Hatalar**: Dosya yok, okunamıyor ya da yolda sıfır bayt var.

**Hata tipi**: Dosya yoksa `NotFound`, sıfır baytta `InvalidArgument`, ötekilerde `Other`.

### GzWriter

```saqut signature
class GzWriter {}
```

Yazmak için açık bir `.gz` dosyası.

#### GzWriter.write

```saqut signature
Result<void> write(data : byte[])
```

Sıradaki baytları yazar.

**Parametreler**

- **data** (`byte[]`): baytlar

**Hatalar**: Dosya kapalı ya da yazma başarısız.

**Hata tipi**: `Closed` ya da `Other`.

#### GzWriter.close

```saqut signature
Result<void> close()
```

Bekleyeni yazıp dosyayı kapatır. İkinci çağrı bir şey yapmaz. **Her zaman çağırın**: `main`'in bitmesi kalanı yazmaz.

**Hatalar**: Kalan yazılamaz.

**Hata tipi**: `Other`.

### GzReader

```saqut signature
class GzReader {}
```

Okumak için açık bir `.gz` dosyası.

#### GzReader.read

```saqut signature
Result<byte[]> read(count : int)
```

En çok `count` açılmış bayt okur.

**Parametreler**

- **count** (`int`): en fazla bayt

**Dönüş**: baytlar; sonda boş dizi.

**Hatalar**: Dosya kapalı, bozuk, kesik, gzip değil ya da okunamıyor. Dosyanın yalnız son birkaç baytı (sağlaması) eksikse eski zlib sürümleri bunu bildirmez; aldığınız veri yine tamdır.

**Hata tipi**: `Closed`; eksi `count`'ta `InvalidArgument`, bozuk dosyada `InvalidData`, ötekilerde `Other`.

#### GzReader.readAll

```saqut signature
Result<byte[]> readAll(maxSize : int)
```

Dosyanın kalanını okur.

**Parametreler**

- **maxSize** (`int`): kabul ettiğiniz en büyük sonuç

**Dönüş**: baytlar.

**Hatalar**: `read` ile aynı, ya da sonuç `maxSize`'dan büyük olacaktır.

**Hata tipi**: `read` ile aynı; fazla büyükse `LimitReached`.

#### GzReader.close

```saqut signature
void close()
```

Dosyayı kapatır. İkinci çağrı bir şey yapmaz.

## İlk örnek

```saqut title="pack.sqt"
import { compress, decompress } from "zlib";

int main() {
    let data : byte[] = byte.create(1000, 7);
    let small : byte[] = compress(data);
    let back : byte[] = decompress(small, 1000) catch e {
        print(e.message);
        return 1;
    };
    print(small.length < 100);
    print(back.length);
    decompress(small, 10) catch e {
        print(e.type);
    };
    return 0;
}
```

```text output
true
1000
LimitReached
```

Sıkıştırılmış veri aslının ne kadar büyük olduğunu söylemez; sınırı siz koyarsınız.

## `.gz` dosyası

```saqut title="gzfile.sqt"
import { openGzWriter, openGzReader, GzWriter, GzReader } from "zlib";

Result<void> work() {
    let writer : GzWriter = openGzWriter("note.gz")?;
    writer.write("hello, hello, hello" as byte[])?;
    writer.close()?;

    let reader : GzReader = openGzReader("note.gz")?;
    print(reader.readAll(1000)? as string);
    reader.close();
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
hello, hello, hello
```

## Kütüphane bulunamazsa

Modül `libz.so.1` kütüphanesini program başlarken arar; yalnız modülü import eden programlarda. Sırayla bakılan yerler:

1. sistemin kütüphane yerleri,
2. programınızın klasörü ve onun `lib/` klasörü,
3. saQut paketinin içinden gelen kopya (yalnız `saqut run`).

Hiçbirinde yoksa program başlamaz; ileti kütüphaneyi ve denenen her yeri yazar.

`saqut build` paketin içine bakmaz. Programın neye ihtiyaç duyduğunu yazar; o kütüphane programı çalıştıran bilgisayarda kurulu olmalı ya da programın yanına veya yanındaki `lib/` klasörüne konmalıdır.
