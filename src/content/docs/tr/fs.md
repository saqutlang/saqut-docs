---
title: "fs"
description: "Dosya ve dizin okuyun, yazın ve yönetin."
---

`fs` modülü dosya ve dizinlerle çalışır. Başarısız olabilen işlem [`Result`](/tr/errors/) döndürür.

## Okuma

- `Result<byte[]> readFile(path : string)`
- `Result<byte[]> readFile(path : string, offset : long, size : int)`

İlki dosyanın tamamını, ikincisi `offset` konumundan `size` bayt okur; çok büyük dosyayı parça parça okumak için bunu kullanın. Açık dosya tutamacı yoktur. İkisi de bayt verir; metne [`utf8` ya da `latin1`](/tr/encoding/) çevirir. Dosya okunamazsa hata döner.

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

- `Result<void> writeFile(path : string, data : byte[])`<br />dosyaya yazar: yoksa oluşturur, varsa içeriğini değiştirir
- `Result<void> appendFile(path : string, data : byte[])`<br />veriyi sona ekler; dosya yoksa oluşturur
- `Result<void> createFile(path : string)`<br />dosya oluşturur; dosya zaten varsa hata
- `Result<void> copyFile(from_ : string, to : string)`<br />dosyayı kopyalar; hedefin üstüne yazar
- `Result<void> renameFile(from_ : string, to : string)`<br />adını değiştirir; hedefin üstüne yazar
- `Result<void> removeFile(path : string)`<br />dosyayı siler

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

- `bool existsFile(path : string)`<br />bu adda bir dosya ya da dizin var mı
- `bool isFile(path : string)`<br />dosya mı
- `bool isDirectory(path : string)`<br />dizin mi
- `Result<bool> isEmpty(path : string)`<br />dosya ya da dizin boş mu
- `Result<long> fileSize(path : string)`<br />bayt olarak boyut
- `Result<long> modifiedTime(path : string)`<br />son değişiklik zamanı, Unix milisaniyesi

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

- `Result<string[]> list(path : string)`<br />dizindeki adlar (yol değil), sıralı
- `Result<string[]> walk(path : string)`<br />altındaki her şeyin, her derinlikte, tam yolları; sembolik bağların içine girmez
- `Result<void> mkdir(path : string)`<br />tek bir dizin oluşturur; üst dizin yoksa ya da ad zaten varsa hata
- `Result<void> rmdir(path : string)`<br />boş dizini siler
- `Result<void> removeAll(path : string)`<br />dizini içindekilerle siler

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

## Yol sınırları

Linux tek bir ad için 255, bütün yol için 4096 bayta izin verir. Daha uzun yolda `existsFile` `false` verir, diğerleri hata döndürür. İçinde sıfır baytı olan yol hatayla reddedilir.

Sırada: [yapılacaklar listesini](/tr/todo-list/) dosyada tutan küçük bir program.
