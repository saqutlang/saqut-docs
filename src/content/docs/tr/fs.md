---
title: "fs"
description: "Dosya ve dizin okuyun, yazın ve yönetin."
tableOfContents:
  maxHeadingLevel: 4
---

`fs` modülü dosya ve dizinlerle çalışır. Başarısız olabilen işlem [`Result`](/tr/errors/) döndürür.

## Başvuru

`fs` modülünün dışa aktardığı bütün adlar. Metotlar için import gerekmez. **Hatalar** altında "sistem reddederse" yazan yerde neden iletidedir; örneğin olmayan dosya ya da eksik izin.

**Hata tipleri**: her giriş [hatasının](/tr/errors/) `type` değerini söyler. "Sistemin nedeni", tipin işletim sisteminin bildirdiği nedene göre seçildiği anlamına gelir (`NotFound`, `AlreadyExists`, `PermissionDenied`, `InvalidArgument`, `Closed`, `ConnectionFailed`, `TimedOut`, `LimitReached`, `Unsupported` ya da `Other`); `e.code` de o nedenin adını tutar, örneğin `"ENOENT"`.

### readFile

```saqut signature
Result<byte[]> readFile(path : string)
Result<byte[]> readFile(
    path : string,
    offset : long,
    size : int
)
```

Dosyanın tamamını ya da `offset` konumundan `size` bayt okur. Dosya sonunda daha az, sonrasında hiç bayt gelmez.

**Parametreler**

- **path** (`string`): dosya
- **offset** (`long`): başlangıç, bayt olarak, 0 ya da daha büyük
- **size** (`int`): en çok kaç bayt, 0 ya da daha büyük

**Dönüş**: baytlar.

**Hatalar**: Sistem reddederse ya da `offset` veya `size` eksiyse.

**Hata tipi**: Negatif `offset` ya da `size` için `InvalidArgument`; öteki durumlarda sistemin nedeni.

### writeFile

```saqut signature
Result<void> writeFile(
    path : string,
    data : byte[]
)
```

Dosyayı yazar: yoksa oluşturur, varsa içeriğini değiştirir. Var olan dosya izinlerini korur.

**Parametreler**

- **path** (`string`): dosya
- **data** (`byte[]`): yeni içerik

**Hatalar**: Sistem reddederse.

**Hata tipi**: Sistemin nedeni.

### appendFile

```saqut signature
Result<void> appendFile(
    path : string,
    data : byte[]
)
```

Dosyanın sonuna veri ekler; dosya yoksa oluşturur.

**Parametreler**

- **path** (`string`): dosya
- **data** (`byte[]`): eklenecek baytlar

**Hatalar**: Sistem reddederse.

**Hata tipi**: Sistemin nedeni.

### existsFile

```saqut signature
bool existsFile(path : string)
```

Bu adda bir dosya ya da dizin var mı?

**Parametreler**

- **path** (`string`): yol

**Dönüş**: `true` ya da `false`.

### isFile

```saqut signature
bool isFile(path : string)
```

Dosya mı?

**Parametreler**

- **path** (`string`): yol

**Dönüş**: `true` ya da `false`.

### isDirectory

```saqut signature
bool isDirectory(path : string)
```

Dizin mi?

**Parametreler**

- **path** (`string`): yol

**Dönüş**: `true` ya da `false`.

### File

```saqut signature
struct File {
    id : long;
    path : string;
}
```

Nerede kaldığını hatırlayan açık bir dosya. İşiniz bitince kapatın.

**Alanlar**

- **id** (`long`): kütüphanenin kullandığı sayı; değiştirmeyin
- **path** (`string`): açılırken verilen yol

#### File.read

```saqut signature
Result<byte[]> read(max : int)
```

Sıradaki baytları okur.

**Parametreler**

- **max** (`int`): en çok bayt sayısı, en az 1

**Dönüş**: baytlar; dosya sonunda boş dizi.

**Hatalar**: Verilen `max` 1'den küçükse, dosya kapalıysa ya da sistem reddederse.

**Hata tipi**: Hatalı `max` için `InvalidArgument`, kapalı dosya için `Closed`; öteki durumlarda sistemin nedeni.

#### File.readLine

```saqut signature
Result<opt<string>> readLine()
```

Sıradaki satırı `\n` olmadan okur. Önündeki `\r` kalır.

**Dönüş**: satır; dosya sonunda `null`.

**Hatalar**: Dosya kapalıysa ya da sistem reddederse.

**Hata tipi**: Kapalı dosya için `Closed`; öteki durumlarda sistemin nedeni.

#### File.write

```saqut signature
Result<void> write(data : byte[])
```

Verinin tamamını bulunulan konuma yazar.

**Parametreler**

- **data** (`byte[]`): baytlar

**Hatalar**: Dosya yalnız okumak için açılmışsa ya da kapalıysa veya sistem reddederse.

**Hata tipi**: Kapalı dosya için `Closed`; öteki durumlarda sistemin nedeni.

#### File.seek

```saqut signature
Result<void> seek(position : long)
```

Bir konuma gider. Konum dosya sonunun ötesinde olabilir.

**Parametreler**

- **position** (`long`): baştan bayt, 0 ya da daha büyük

**Hatalar**: Konum eksiyse ya da dosya kapalıysa.

**Hata tipi**: Negatif sayı için `InvalidArgument`, kapalı dosya için `Closed`; öteki durumlarda sistemin nedeni.

#### File.position

```saqut signature
Result<long> position()
```

Sonraki okuma ya da yazmanın yerini sorar.

**Dönüş**: baştan bayt.

**Hatalar**: Dosya kapalıysa ya da sistem reddederse.

**Hata tipi**: Kapalı dosya için `Closed`; öteki durumlarda sistemin nedeni.

#### File.truncate

```saqut signature
Result<void> truncate(size : long)
```

Dosyayı keser ya da (sıfırlarla) uzatır. Konum değişmez.

**Parametreler**

- **size** (`long`): yeni boyut, bayt, 0 ya da daha büyük

**Hatalar**: Boyut eksiyse, dosya kapalıysa ya da sistem reddederse.

**Hata tipi**: Negatif sayı için `InvalidArgument`, kapalı dosya için `Closed`; öteki durumlarda sistemin nedeni.

#### File.sync

```saqut signature
Result<void> sync()
```

Yazılan veri diske gerçekten ulaşana kadar bekler.

**Hatalar**: Dosya kapalıysa ya da sistem reddederse.

**Hata tipi**: Kapalı dosya için `Closed`; öteki durumlarda sistemin nedeni.

#### File.tryLock

```saqut signature
Result<bool> tryLock()
```

Başka tutan yoksa dosyanın kilidini alır. Kilit yalnız onu isteyenleri dışarıda tutar.

**Dönüş**: başkası tutuyorsa `false`.

**Hatalar**: Dosya kapalıysa ya da sistem reddederse.

**Hata tipi**: Kapalı dosya için `Closed`; öteki durumlarda sistemin nedeni.

#### File.lock

```saqut signature
Result<void> lock()
```

[`File.tryLock`](/tr/fs/#filetrylock) gibidir, ama kilit boşalana kadar bekler.

**Hatalar**: Dosya kapalıysa ya da sistem reddederse.

**Hata tipi**: Kapalı dosya için `Closed`; öteki durumlarda sistemin nedeni.

#### File.unlock

```saqut signature
Result<void> unlock()
```

Kilidi bırakır.

**Hatalar**: Dosya kapalıysa ya da sistem reddederse.

**Hata tipi**: Kapalı dosya için `Closed`; öteki durumlarda sistemin nedeni.

#### File.close

```saqut signature
void close()
```

Dosyayı kapatır ve kilidini bırakır. İkinci kez kapatmak bir şey yapmaz.

### openRead

```saqut signature
Result<File> openRead(path : string)
```

Var olan bir dosyayı okumak için açar.

**Parametreler**

- **path** (`string`): dosya

**Dönüş**: bir [`File`](/tr/fs/#file).

**Hatalar**: Sistem reddederse.

**Hata tipi**: Sistemin nedeni.

### openWrite

```saqut signature
Result<File> openWrite(path : string)
```

Dosyayı yazmak için açar: yoksa oluşturur, varsa içini boşaltır.

**Parametreler**

- **path** (`string`): dosya

**Dönüş**: bir [`File`](/tr/fs/#file).

**Hatalar**: Sistem reddederse.

**Hata tipi**: Sistemin nedeni.

### openAppend

```saqut signature
Result<File> openAppend(path : string)
```

Sonuna yazmak için açar; gerekirse oluşturur. Her yazma sona gider.

**Parametreler**

- **path** (`string`): dosya

**Dönüş**: bir [`File`](/tr/fs/#file).

**Hatalar**: Sistem reddederse.

**Hata tipi**: Sistemin nedeni.

### openUpdate

```saqut signature
Result<File> openUpdate(path : string)
```

Var olan dosyayı boşaltmadan okuyup yazmak için açar.

**Parametreler**

- **path** (`string`): dosya

**Dönüş**: bir [`File`](/tr/fs/#file).

**Hatalar**: Dosya yoksa ya da sistem reddederse.

**Hata tipi**: Sistemin nedeni.

### list

```saqut signature
Result<string[]> list(path : string)
```

Dizindeki adları (yolları değil) listeler.

**Parametreler**

- **path** (`string`): dizin

**Dönüş**: sıralı adlar.

**Hatalar**: Sistem reddederse.

**Hata tipi**: Sistemin nedeni.

### walk

```saqut signature
Result<string[]> walk(path : string)
```

Bir dizinin altındaki her şeyi, her derinlikte listeler. Sembolik bağların içine girmez.

**Parametreler**

- **path** (`string`): dizin

**Dönüş**: her biri `path` ile başlayan sıralı yollar.

**Hatalar**: Yol dizin değilse ya da sistem reddederse.

**Hata tipi**: Sistemin nedeni.

### mkdir

```saqut signature
Result<void> mkdir(path : string)
```

Tek bir dizin oluşturur. Üst dizin var olmalıdır.

**Parametreler**

- **path** (`string`): dizin

**Hatalar**: Üst dizin yoksa, ad zaten varsa ya da sistem reddederse.

**Hata tipi**: Sistemin nedeni.

### mkdirAll

```saqut signature
Result<void> mkdirAll(path : string)
```

Dizini ve eksik bütün üst dizinleri oluşturur. Zaten varsa hata değildir.

**Parametreler**

- **path** (`string`): dizin

**Hatalar**: Yolun bir parçası dosyaysa ya da sistem reddederse.

**Hata tipi**: Sistemin nedeni.

### removeFile

```saqut signature
Result<void> removeFile(path : string)
```

Bir dosyayı ya da sembolik bağı siler; dizini değil.

**Parametreler**

- **path** (`string`): dosya

**Hatalar**: Yol bir dizinse ya da sistem reddederse.

**Hata tipi**: Sistemin nedeni.

### removeAll

```saqut signature
Result<void> removeAll(path : string)
```

Dizini içindeki her şeyle siler; tek bir dosyayı da siler. Sormaz. Sembolik bağın kendisi silinir, gösterdiği değil.

**Parametreler**

- **path** (`string`): yol

**Hatalar**: Yol yoksa ya da sistem reddederse.

**Hata tipi**: Sistemin nedeni.

### rmdir

```saqut signature
Result<void> rmdir(path : string)
```

Boş bir dizini siler.

**Parametreler**

- **path** (`string`): dizin

**Hatalar**: Dizin boş değilse ya da sistem reddederse.

**Hata tipi**: Sistemin nedeni.

### copyFile

```saqut signature
Result<void> copyFile(
    from_ : string,
    to : string
)
```

Dosyayı kopyalar; hedef varsa yerine geçer.

**Parametreler**

- **from_** (`string`): kopyalanacak dosya
- **to** (`string`): hedef

**Hatalar**: İki ad aynı dosyaysa ya da sistem reddederse.

**Hata tipi**: İki ad aynı dosyaysa `InvalidArgument`; öteki durumlarda sistemin nedeni.

### renameFile

```saqut signature
Result<void> renameFile(
    from_ : string,
    to : string
)
```

Dosyanın adını değiştirir ya da taşır; hedef varsa yerine geçer.

**Parametreler**

- **from_** (`string`): eski ad
- **to** (`string`): yeni ad

**Hatalar**: Sistem reddederse.

**Hata tipi**: Sistemin nedeni.

### copyDirectory

```saqut signature
Result<void> copyDirectory(
    from_ : string,
    to : string
)
```

Dizini içindekilerle kopyalar. Bağlar bağ kalır, izinler korunur. Hata olursa kopyalanmış olan kalır.

**Parametreler**

- **from_** (`string`): kopyalanacak dizin
- **to** (`string`): hedef; var olmamalı, üst dizini var olmalı

**Hatalar**: Kaynak dizin değilse, hedef varsa ya da kaynağın içindeyse veya sistem reddederse.

**Hata tipi**: Yanlış kaynak ya da kaynağın içindeki hedef için `InvalidArgument`, hedef varsa `AlreadyExists`; öteki durumlarda sistemin nedeni.

### createFile

```saqut signature
Result<void> createFile(path : string)
```

Yeni boş bir dosya oluşturur.

**Parametreler**

- **path** (`string`): dosya

**Hatalar**: Ad zaten varsa ya da sistem reddederse.

**Hata tipi**: Sistemin nedeni.

### isEmpty

```saqut signature
Result<bool> isEmpty(path : string)
```

İçi boş bir dizin ya da boyutu 0 olan bir dosya mı?

**Parametreler**

- **path** (`string`): yol

**Dönüş**: `true` ya da `false`.

**Hatalar**: Sistem reddederse.

**Hata tipi**: Sistemin nedeni.

### fileSize

```saqut signature
Result<long> fileSize(path : string)
```

Dosyanın boyutunu sorar.

**Parametreler**

- **path** (`string`): dosya

**Dönüş**: bayt olarak boyut.

**Hatalar**: Yol bir dizinse ya da sistem reddederse.

**Hata tipi**: Sistemin nedeni.

### modifiedTime

```saqut signature
Result<long> modifiedTime(path : string)
```

Son değişiklik zamanını sorar.

**Parametreler**

- **path** (`string`): yol

**Dönüş**: 1970-01-01 UTC'den bu yana milisaniye.

**Hatalar**: Sistem reddederse.

**Hata tipi**: Sistemin nedeni.

### FileInfo struct

```saqut signature
struct FileInfo {
    size : long;
    modified : long;
    mode : int;
    owner : int;
    group : int;
    kind : FileKind;
}
```

Bir dosya ya da dizinin ayrıntıları.

**Alanlar**

- **size** (`long`): bayt
- **modified** (`long`): son değişiklik, 1970 UTC'den bu yana milisaniye
- **mode** (`int`): izin bitleri, 0 ile 4095 (sekizli 644, 420 eder)
- **owner** (`int`): sahibin numarası
- **group** (`int`): grubun numarası
- **kind** (`FileKind`): bir [`FileKind`](/tr/fs/#filekind)

### FileKind

```saqut signature
enum FileKind {
    File,
    Directory,
    Symlink,
    Other
}
```

Bir yolun neyi adlandırdığı; [`FileInfo`](/tr/fs/#fileinfo-struct) içindedir.

**Değerler**

- **File**: sıradan dosya
- **Directory**: dizin
- **Symlink**: sembolik bağ; yalnız [`linkInfo`](/tr/fs/#linkinfo) bildirir
- **Other**: başka bir şey, örneğin aygıt

### fileInfo

```saqut signature
Result<FileInfo> fileInfo(path : string)
```

Ayrıntıları sorar. Sembolik bağ izlenir.

**Parametreler**

- **path** (`string`): yol

**Dönüş**: bir [`FileInfo`](/tr/fs/#fileinfo-struct).

**Hatalar**: Sistem reddederse.

**Hata tipi**: Sistemin nedeni.

### linkInfo

```saqut signature
Result<FileInfo> linkInfo(path : string)
```

[`fileInfo`](/tr/fs/#fileinfo) gibidir, bağın kendisi için.

**Parametreler**

- **path** (`string`): yol

**Dönüş**: bir [`FileInfo`](/tr/fs/#fileinfo-struct).

**Hatalar**: Sistem reddederse.

**Hata tipi**: Sistemin nedeni.

### setPermissions

```saqut signature
Result<void> setPermissions(
    path : string,
    mode : int
)
```

İzin bitlerini değiştirir. Sembolik bağ izlenir.

**Parametreler**

- **path** (`string`): yol
- **mode** (`int`): 0 ile 4095; sekizli 755, 493 eder

**Hatalar**: Sayı aralık dışındaysa ya da sistem reddederse.

**Hata tipi**: Sistemin nedeni.

### isExecutable

```saqut signature
bool isExecutable(path : string)
```

Bu program dosyayı çalıştırabilir mi?

**Parametreler**

- **path** (`string`): dosya

**Dönüş**: `true` ya da `false`.

### setModifiedTime

```saqut signature
Result<void> setModifiedTime(
    path : string,
    milliseconds : long
)
```

Son değişiklik zamanını ayarlar.

**Parametreler**

- **path** (`string`): yol
- **milliseconds** (`long`): 1970 UTC'den bu yana

**Hatalar**: Sistem reddederse.

**Hata tipi**: Sistemin nedeni.

### symlink

```saqut signature
Result<void> symlink(
    target : string,
    path : string
)
```

Sembolik bağ yapar: başka bir yolu gösteren dosya.

**Parametreler**

- **target** (`string`): gösterdiği yer, yazıldığı gibi
- **path** (`string`): yeni bağ

**Hatalar**: Sistem reddederse, örneğin ad zaten varsa.

**Hata tipi**: Sistemin nedeni.

### hardLink

```saqut signature
Result<void> hardLink(
    target : string,
    path : string
)
```

Bir dosyaya ikinci bir ad verir.

**Parametreler**

- **target** (`string`): var olan dosya
- **path** (`string`): ikinci ad

**Hatalar**: Sistem reddederse.

**Hata tipi**: Sistemin nedeni.

### readLink

```saqut signature
Result<string> readLink(path : string)
```

Sembolik bağın nereyi gösterdiğini okur.

**Parametreler**

- **path** (`string`): bağ

**Dönüş**: bağda yazıldığı gibi hedef.

**Hatalar**: Yol bağ değilse ya da sistem reddederse.

**Hata tipi**: Sistemin nedeni.

### realPath

```saqut signature
Result<string> realPath(path : string)
```

Bağlar, `.` ve `..` olmadan tam yolu verir.

**Parametreler**

- **path** (`string`): var olan bir yol

**Dönüş**: yol.

**Hatalar**: Yol yoksa ya da sistem reddederse.

**Hata tipi**: Sistemin nedeni.

### createTempFile

```saqut signature
Result<string> createTempFile(
    prefix : string
)
```

Geçici dizinde yalnız size ait yeni boş bir dosya oluşturur. Silmek size düşer.

**Parametreler**

- **prefix** (`string`): adın başı, `/` içermez

**Dönüş**: yol.

**Hatalar**: Önekte `/` varsa ya da sistem reddederse.

**Hata tipi**: `/` içeren önek için `InvalidArgument`; öteki durumlarda sistemin nedeni.

### createTempDirectory

```saqut signature
Result<string> createTempDirectory(
    prefix : string
)
```

[`createTempFile`](/tr/fs/#createtempfile) gibidir, dizin yapar. [`removeAll`](/tr/fs/#removeall) siler.

**Parametreler**

- **prefix** (`string`): adın başı, `/` içermez

**Dönüş**: yol.

**Hatalar**: Önekte `/` varsa ya da sistem reddederse.

**Hata tipi**: `/` içeren önek için `InvalidArgument`; öteki durumlarda sistemin nedeni.

### writeFileAtomic

```saqut signature
Result<void> writeFileAtomic(
    path : string,
    data : byte[]
)
```

İçeriği, okuyan hiçbir zaman yarım dosya görmeyecek biçimde değiştirir. Var olan dosyanın izinleri korunur.

**Parametreler**

- **path** (`string`): dosya
- **data** (`byte[]`): yeni içerik

**Hatalar**: Sistem reddederse.

**Hata tipi**: Sistemin nedeni.

### DiskSpace struct

```saqut signature
struct DiskSpace {
    total : long;
    available : long;
}
```

Bir dosya sisteminin alanı, bayt olarak.

**Alanlar**

- **total** (`long`): toplam boyutu
- **available** (`long`): hâlâ kullanabileceğiniz

### diskSpace

```saqut signature
Result<DiskSpace> diskSpace(path : string)
```

Yolun bulunduğu dosya sisteminin alanını sorar.

**Parametreler**

- **path** (`string`): yol

**Dönüş**: bir [`DiskSpace`](/tr/fs/#diskspace-struct).

**Hatalar**: Sistem reddederse.

**Hata tipi**: Sistemin nedeni.

### FileChangeKind

```saqut signature
enum FileChangeKind {
    Created,
    Changed,
    Removed,
    Renamed,
    Overflow
}
```

Bir [`FileChange`](/tr/fs/#filechange) değerinin türü.

**Değerler**

- **Created**: yeni bir şey, içeri taşınan da
- **Changed**: içerik ya da öznitelik; birden çok kez gelebilir
- **Removed**: silindi ya da dışarı taşındı
- **Renamed**: dizin içinde adı değişti
- **Overflow**: değişiklikler kayboldu; dizine yeniden bakın

### FileChange

```saqut signature
struct FileChange {
    path : string;
    oldPath : opt<string>;
    kind : FileChangeKind;
}
```

Bir değişiklik; [`watch`](/tr/fs/#watch) verir.

**Alanlar**

- **path** (`string`): izlenen yolla başlayan yol
- **oldPath** (`opt<string>`): `Renamed` öncesindeki ad, yoksa `null`
- **kind** (`FileChangeKind`): bir [`FileChangeKind`](/tr/fs/#filechangekind)

### watch

```saqut signature
Result<channel<FileChange>> watch(
    path : string
)
```

Bir dizinin (ya da tek dosyanın) değişikliklerini oldukça bildirir. Alt dizinlerin içi izlenmez. Durdurmak için kanalı kapatın; yol silinince de biter.

**Parametreler**

- **path** (`string`): izlenecek yol

**Dönüş**: bir `channel<FileChange>`; bkz. [`FileChange`](/tr/fs/#filechange).

**Hatalar**: Sistem reddederse, örneğin yol yoksa.

**Hata tipi**: Sistemin nedeni.

### glob

```saqut signature
Result<string[]> glob(pattern : string)
```

Kalıba uyan yolları bulur: `*` bir adın herhangi harfleri, `?` tek harf, `[a-z]` ve `[!a-z]` bir kümeden biri, `**` istenen sayıda dizin. `.` ile başlayan adlar için kalıp da öyle başlamalıdır.

**Parametreler**

- **pattern** (`string`): kalıp; `/` ile biterse yalnız dizinler

**Dönüş**: sıralı yollar; uyan yoksa boş dizi.

**Hatalar**: Kapanmamış bir `[`.

**Hata tipi**: `InvalidArgument`.

## Okuma

Başvuruda: [`readFile`](/tr/fs/#readfile).

`readFile` dosyanın tamamını ya da bir bölümünü okur; çok büyük dosyada ikinci biçimi kullanın. Bir dosyayı azar azar okumak için aşağıdaki [açık dosyalar](#açık-dosyalar) bölümüne bakın. Bayt verir; metne [`utf8` ya da `latin1`](/tr/encoding/) çevirir.

```saqut title="read.sqt"
import { readFile, writeFile } from "fs";
import { encode, decode } from "utf8";

Result<void> work() {
    writeFile("notes.txt", encode("hello, file"))?;

    let all : byte[] = readFile("notes.txt")?;
    print(decode(all)?);

    let offset : long = 7;
    let part : byte[] = readFile("notes.txt", offset, 4)?;
    print(decode(part)?);
    return;
}

int main() {
    work() catch e {
        print(e.message);
    };
    readFile("missing.txt") catch e {
        print(e.message);
        yield [];
    };
    return 0;
}
```

```text output
hello, file
file
readFile "missing.txt": No such file or directory
```

Konum `long` tipindedir; bu yüzden onu bir `long` değişkeninde tutun.

## Yazma

Başvuruda: [`writeFile`](/tr/fs/#writefile), [`appendFile`](/tr/fs/#appendfile), [`createFile`](/tr/fs/#createfile), [`copyFile`](/tr/fs/#copyfile), [`renameFile`](/tr/fs/#renamefile), [`removeFile`](/tr/fs/#removefile).

İşlem yapılamazsa hata döner. `Result<void>` değer taşımayan sonuçtur: yalnız başarı ya da hata.

`Result<void>` döndüren bir fonksiyonda `return;` başarı demektir. Hata, çağrının yanında deyim olarak ele alınabilir: `f() catch e { ... };`. Yerine konacak bir değer olmadığı için `??` ve `yield` kullanılmaz.

```saqut title="write.sqt"
import { writeFile, appendFile, createFile, readFile } from "fs";
import { encode, decode } from "utf8";

Result<void> save() {
    writeFile("log.txt", encode("first\n"))?;
    appendFile("log.txt", encode("second\n"))?;
    print(decode(readFile("log.txt")?)?);
    return;
}

int main() {
    save() catch e {
        print(e.message);
    };
    createFile("log.txt") catch e {
        print(e.message);
    };
    return 0;
}
```

```text output
first
second

createFile "log.txt": File exists
```

## Bir yol hakkında soru sormak

Başvuruda: [`existsFile`](/tr/fs/#existsfile), [`isFile`](/tr/fs/#isfile), [`isDirectory`](/tr/fs/#isdirectory), [`isEmpty`](/tr/fs/#isempty), [`fileSize`](/tr/fs/#filesize), [`modifiedTime`](/tr/fs/#modifiedtime).

`bool` döndürenler hata vermez; diğerleri yol incelenemezse hata döner.

```saqut title="info.sqt"
import { writeFile, existsFile, isFile, isDirectory, fileSize } from "fs";
import { encode } from "utf8";

int main() {
    writeFile("notes.txt", encode("12345")) catch e {
        print(e.message);
    };
    if (existsFile("notes.txt")) {
        let size : long = fileSize("notes.txt") ?? 0;
        print(size.toString());
    }
    print(isFile("notes.txt").toString());
    print(isDirectory("notes.txt").toString());
    return 0;
}
```

```text output
5
true
false
```

## Dizinler

Başvuruda: [`list`](/tr/fs/#list), [`walk`](/tr/fs/#walk), [`mkdir`](/tr/fs/#mkdir), [`rmdir`](/tr/fs/#rmdir), [`removeAll`](/tr/fs/#removeall).

`rmdir` boş olmayan dizinde hata döner.

```saqut title="dirs.sqt"
import { mkdir, writeFile, list, walk, rmdir, removeAll } from "fs";
import { encode } from "utf8";

Result<void> work() {
    mkdir("out")?;
    mkdir("out/images")?;
    writeFile("out/a.txt", encode("a"))?;
    writeFile("out/images/b.txt", encode("b"))?;

    print(list("out")?.join(", "));
    print(walk("out")?.join(", "));

    rmdir("out") catch e {
        print(e.message);
    };
    removeAll("out")?;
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
a.txt, images
out/a.txt, out/images, out/images/b.txt
rmdir "out": Directory not empty
```

`removeAll` yolun altındaki her şeyi sormadan siler. Ona yalnız programınızın kendi oluşturduğu bir dizini verin.

## Açık dosyalar

Bazen dosyanın tamamını birden istemezsiniz. `File`, nerede kaldığını hatırlayan açık bir dosyadır; satır satır okuyabilir ya da tek bir yerini değiştirebilirsiniz.

Başvuruda: [`File`](/tr/fs/#file), [`openRead`](/tr/fs/#openread), [`openWrite`](/tr/fs/#openwrite), [`openAppend`](/tr/fs/#openappend), [`openUpdate`](/tr/fs/#openupdate).

`File` üyeleri:

Başvuruda: [`File.read`](/tr/fs/#fileread), [`File.readLine`](/tr/fs/#filereadline), [`File.write`](/tr/fs/#filewrite), [`File.seek`](/tr/fs/#fileseek), [`File.position`](/tr/fs/#fileposition), [`File.truncate`](/tr/fs/#filetruncate), [`File.sync`](/tr/fs/#filesync), [`File.close`](/tr/fs/#fileclose).

Açtığınızı kapatın: normal biten thread dosyalarını açık bırakır. Thread panic ile ölürse sahip olduğu dosyalar kapatılır ([ne olunca ne durur](/tr/what-stops-when/)).

```saqut title="handle.sqt"
import { openWrite, openRead, openAppend, openUpdate, File } from "fs";

Result<void> work() {
    let out : File = openWrite("data.txt")?;
    out.write("one\ntwo\n" as byte[])?;
    out.close();

    let more : File = openAppend("data.txt")?;
    more.write("three\n" as byte[])?;
    more.close();

    let input : File = openRead("data.txt")?;
    while (true) {
        let next : opt<string> = input.readLine()?;
        let line : string = next else {
            break;
        };
        print(line);
    }
    input.close();

    let edit : File = openUpdate("data.txt")?;
    edit.seek(4)?;
    edit.write("TWO" as byte[])?;
    print(edit.position()?.toString());
    edit.seek(0)?;
    print(edit.read(7)? as string);
    edit.truncate(4)?;
    edit.sync()?;
    edit.close();

    openUpdate("missing.txt")?;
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
one
two
three
7
one
TWO
openUpdate "missing.txt": No such file or directory
```

### Kilitler

**Kilit**, iki programın aynı dosya üzerinde aynı anda çalışmasını önler. Yalnız kilidi soran programları dışarıda tutar.

Başvuruda: [`File.tryLock`](/tr/fs/#filetrylock), [`File.lock`](/tr/fs/#filelock), [`File.unlock`](/tr/fs/#fileunlock).

`close` da kilidi bırakır.

```saqut title="lock.sqt"
import { openWrite, File } from "fs";

Result<void> work() {
    let first : File = openWrite("job.lock")?;
    let second : File = openWrite("job.lock")?;
    print(first.tryLock()?.toString());
    print(second.tryLock()?.toString());
    first.unlock()?;
    second.lock()?;
    print("second holds the lock");
    first.close();
    second.close();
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
false
second holds the lock
```

## Ayrıntılar, bağlantılar ve izinler

Başvuruda: [`fileInfo`](/tr/fs/#fileinfo), [`linkInfo`](/tr/fs/#linkinfo), [`FileInfo`](/tr/fs/#fileinfo-struct), [`FileKind`](/tr/fs/#filekind), [`setPermissions`](/tr/fs/#setpermissions), [`isExecutable`](/tr/fs/#isexecutable), [`setModifiedTime`](/tr/fs/#setmodifiedtime), [`symlink`](/tr/fs/#symlink), [`hardLink`](/tr/fs/#hardlink), [`readLink`](/tr/fs/#readlink), [`realPath`](/tr/fs/#realpath).

```saqut title="info.sqt"
import { writeFile, fileInfo, linkInfo, setPermissions, isExecutable, setModifiedTime, modifiedTime, symlink, hardLink, readLink, realPath, FileInfo, FileKind } from "fs";
import { basename } from "path";

Result<void> work() {
    writeFile("run.sh", "#!/bin/sh\n" as byte[])?;
    print(isExecutable("run.sh").toString());
    setPermissions("run.sh", 493)?; // 493 is octal 755
    print(isExecutable("run.sh").toString());

    setModifiedTime("run.sh", 0)?;
    print(modifiedTime("run.sh")?.toString());

    symlink("run.sh", "link")?;
    hardLink("run.sh", "second")?;
    let target : FileInfo = fileInfo("link")?;
    let link : FileInfo = linkInfo("link")?;
    print((target.kind == FileKind.File).toString());
    print((link.kind == FileKind.Symlink).toString());
    print(target.size.toString());
    print(target.mode);
    print(readLink("link")?);
    print(basename(realPath("link")?));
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
false
true
0
true
true
10
493
run.sh
run.sh
```

## Başka dizin ve dosya araçları

Başvuruda: [`mkdirAll`](/tr/fs/#mkdirall), [`createTempFile`](/tr/fs/#createtempfile), [`createTempDirectory`](/tr/fs/#createtempdirectory), [`writeFileAtomic`](/tr/fs/#writefileatomic), [`diskSpace`](/tr/fs/#diskspace), [`copyDirectory`](/tr/fs/#copydirectory), [`glob`](/tr/fs/#glob).

```saqut title="more.sqt"
import { mkdirAll, createTempFile, createTempDirectory, writeFileAtomic, diskSpace, copyDirectory, glob, readFile, removeFile, removeAll, DiskSpace } from "fs";

Result<void> work() {
    mkdirAll("site/posts/2026")?;
    writeFileAtomic("site/posts/a.md", "A" as byte[])?;
    writeFileAtomic("site/posts/2026/b.md", "B" as byte[])?;
    print(glob("site/**/*.md")?.join(", "));
    print(glob("site/posts/?.md")?.join(", "));

    copyDirectory("site", "backup")?;
    print(readFile("backup/posts/a.md")? as string);
    copyDirectory("site", "backup") catch e {
        print(e.message);
    };

    let file : string = createTempFile("note-")?;
    let folder : string = createTempDirectory("work-")?;
    print((file != folder).toString());
    removeFile(file)?;
    removeAll(folder)?;

    let space : DiskSpace = diskSpace(".")?;
    print((space.available <= space.total).toString());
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
site/posts/2026/b.md, site/posts/a.md
site/posts/a.md
A
copyDirectory "backup": the destination exists already
true
true
```

## Değişiklikleri izleme

Başvuruda: [`watch`](/tr/fs/#watch), [`FileChange`](/tr/fs/#filechange), [`FileChangeKind`](/tr/fs/#filechangekind).

Yalnız dizinin kendisi izlenir, alt dizinlerin içi izlenmez. Durdurmak için kanalı kapatın.

```saqut title="watch.sqt"
import { watch, writeFile, removeFile, mkdir, FileChange, FileChangeKind } from "fs";

Result<void> work() {
    mkdir("inbox")?;
    let changes : channel<FileChange> = watch("inbox")?;
    writeFile("inbox/a.txt", "x" as byte[])?;
    removeFile("inbox/a.txt")?;
    for (const change : FileChange in changes) {
        if (change.kind == FileChangeKind.Created) {
            print("created " + change.path);
        }
        if (change.kind == FileChangeKind.Removed) {
            print("removed " + change.path);
            break;
        }
    }
    changes.close();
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
created inbox/a.txt
removed inbox/a.txt
```

## Yol sınırları

Linux tek bir ad için 255, bütün yol için 4096 bayta izin verir. Daha uzun yolda `existsFile` `false` verir, diğerleri hata döndürür. İçinde sıfır baytı olan yol hatayla reddedilir.

Sırada: [yapılacaklar listesini](/tr/todo-list/) dosyada tutan küçük bir program.
