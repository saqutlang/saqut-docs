---
title: "fs"
description: "Dosya ve dizin okuyun, yazın ve yönetin."
upcoming: true
---

`fs` modülü dosya ve dizinlerle çalışır. Başarısız olabilen işlem [`Result`](/tr/errors/) döndürür.

## Okuma

```text
Result<byte[]> readFile(path : string)
Result<byte[]> readFile(path : string, offset : long, size : int)
```

İlki dosyanın tamamını, ikincisi `offset` konumundan `size` bayt okur; çok büyük dosyayı parça parça okumak için bunu kullanın. Açık dosya tutamacı yoktur. İkisi de bayt verir; metne [`utf8` ya da `latin1`](/tr/encoding/) çevirir. Dosya okunamazsa hata döner.

```c title="read.sqt"
import { readFile } from "fs";
import { decode } from "utf8";

int main() {
    let data : byte[] = readFile("notes.txt") catch e {
        print(e.message);
        yield [];
    };
    print(decode(data) ?? "not valid UTF-8");
    return 0;
}
```

## Yazma

```text
Result<void> writeFile(path : string, data : byte[])     // veriyi dosyaya yazar
Result<void> appendFile(path : string, data : byte[])    // veriyi dosyanın sonuna ekler
Result<void> createFile(path : string)                   // dosya oluşturur
Result<void> copyFile(from_ : string, to : string)       // dosyayı kopyalar
Result<void> renameFile(from_ : string, to : string)     // adını değiştirir
Result<void> removeFile(path : string)                   // dosyayı siler
```

İşlem yapılamazsa hata döner. `Result<void>` değer taşımayan sonuçtur: yalnız başarı ya da hata.

```c title="write.sqt"
import { writeFile, appendFile } from "fs";
import { encode } from "utf8";

Result<int> save() {
    writeFile("log.txt", encode("first\n"))?;
    appendFile("log.txt", encode("second\n"))?;
    return 0;
}

int main() {
    let done : int = save() catch e {
        print(e.message);
        yield 1;
    };
    return done;
}
```

## Bir yol hakkında soru sormak

```text
bool         existsFile(path : string)      // dosya var mı
bool         isFile(path : string)          // dosya mı
bool         isDirectory(path : string)     // dizin mi
Result<bool> isEmpty(path : string)         // boş mu
Result<long> fileSize(path : string)        // bayt olarak boyut
Result<long> modifiedTime(path : string)    // son değişiklik zamanı
```

`bool` döndürenler hata vermez; diğerleri yol incelenemezse hata döner.

```c title="info.sqt"
import { existsFile, isDirectory, fileSize } from "fs";

int main() {
    if (existsFile("notes.txt")) {
        let size : long = fileSize("notes.txt") ?? 0;
        print(size.toString());
    }
    print(isDirectory("docs").toString());
    return 0;
}
```

## Dizinler

```text
Result<string[]> list(path : string)        // dizinin girdileri
Result<string[]> walk(path : string)        // dizin ağacını gezer
Result<void>     mkdir(path : string)       // dizin oluşturur
Result<void>     rmdir(path : string)       // boş dizini siler
Result<void>     removeAll(path : string)   // dizini içindekilerle siler
```

`rmdir` boş olmayan dizinde hata döner.

```c title="dirs.sqt"
import { mkdir, list, removeAll } from "fs";

Result<int> work() {
    mkdir("out")?;
    let names : string[] = list(".")?;
    print(names.length);
    removeAll("out")?;
    return 0;
}

int main() {
    return work() ?? 1;
}
```

## Yol sınırları

Linux tek bir ad için 255, bütün yol için 4096 bayta izin verir. Daha uzun yolda `existsFile` `false` verir, diğerleri hata döndürür. İçinde sıfır baytı olan yol hatayla reddedilir.
