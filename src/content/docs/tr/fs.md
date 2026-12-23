---
title: "fs"
description: "Dosya ve dizin okuyun, yazın ve yönetin."
upcoming: true
---

`fs` modülü dosya ve dizinlerle çalışır. Başarısız olabilen işlem [`Result`](/tr/errors/) döndürür.

## Okuma

- `Result<byte[]> readFile(path : string)`
- `Result<byte[]> readFile(path : string, offset : long, size : int)`

İlki dosyanın tamamını, ikincisi `offset` konumundan `size` bayt okur; çok büyük dosyayı parça parça okumak için bunu kullanın. Açık dosya tutamacı yoktur. İkisi de bayt verir; metne [`utf8` ya da `latin1`](/tr/encoding/) çevirir. Dosya okunamazsa hata döner.

```saqut title="read.sqt"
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

- `Result<void> writeFile(path : string, data : byte[])`<br />dosyaya yazar: yoksa oluşturur, varsa içeriğini değiştirir
- `Result<void> appendFile(path : string, data : byte[])`<br />veriyi sona ekler; dosya yoksa oluşturur
- `Result<void> createFile(path : string)`<br />dosya oluşturur; dosya zaten varsa hata
- `Result<void> copyFile(from_ : string, to : string)`<br />dosyayı kopyalar; hedefin üstüne yazar
- `Result<void> renameFile(from_ : string, to : string)`<br />adını değiştirir; hedefin üstüne yazar
- `Result<void> removeFile(path : string)`<br />dosyayı siler

İşlem yapılamazsa hata döner. `Result<void>` değer taşımayan sonuçtur: yalnız başarı ya da hata.

```saqut title="write.sqt"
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

- `bool existsFile(path : string)`<br />dosya var mı
- `bool isFile(path : string)`<br />dosya mı
- `bool isDirectory(path : string)`<br />dizin mi
- `Result<bool> isEmpty(path : string)`<br />dosya ya da dizin boş mu
- `Result<long> fileSize(path : string)`<br />bayt olarak boyut
- `Result<long> modifiedTime(path : string)`<br />son değişiklik zamanı, Unix milisaniyesi

`bool` döndürenler hata vermez; diğerleri yol incelenemezse hata döner.

```saqut title="info.sqt"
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

- `Result<string[]> list(path : string)`<br />dizindeki adlar (yol değil), sıralı
- `Result<string[]> walk(path : string)`<br />altındaki her şeyin, her derinlikte, tam yolları; sembolik bağların içine girmez
- `Result<void> mkdir(path : string)`<br />tek bir dizin oluşturur; üst dizin yoksa ya da ad zaten varsa hata
- `Result<void> rmdir(path : string)`<br />boş dizini siler
- `Result<void> removeAll(path : string)`<br />dizini içindekilerle siler

`rmdir` boş olmayan dizinde hata döner.

```saqut title="dirs.sqt"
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
