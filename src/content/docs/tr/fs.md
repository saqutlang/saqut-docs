---
title: "fs"
description: "Dosya ve dizin okuyun, yazın ve yönetin."
---

`fs` modülü dosya ve dizinlerle çalışır. Başarısız olabilen işlem [`Result`](/tr/errors/) döndürür.

## Okuma

- `Result<byte[]> readFile(path : string)`
- `Result<byte[]> readFile(path : string, offset : long, size : int)`

İlki dosyanın tamamını, ikincisi `offset` konumundan `size` bayt okur; çok büyük dosyayı parça parça okumak için bunu kullanın. Bir dosyayı azar azar okumak için aşağıdaki [açık dosyalar](#açık-dosyalar) bölümüne bakın. İkisi de bayt verir; metne [`utf8` ya da `latin1`](/tr/encoding/) çevirir. Dosya okunamazsa hata döner.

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

## Açık dosyalar

Bazen dosyanın tamamını birden istemezsiniz. `File`, nerede kaldığını hatırlayan açık bir dosyadır; satır satır okuyabilir ya da tek bir yerini değiştirebilirsiniz.

- `struct File`
- `Result<File> openRead(path : string)`<br />var olan dosya, okumak için
- `Result<File> openWrite(path : string)`<br />yazmak için: dosyayı oluşturur ya da boşaltır
- `Result<File> openAppend(path : string)`<br />sonuna yazmak için; gerekirse dosyayı oluşturur
- `Result<File> openUpdate(path : string)`<br />**var olan** dosyayı boşaltmadan okumak ve yazmak için. Dosya oluşturmaz.

`File` üyeleri:

- `Result<byte[]> read(max : int)`<br />en çok `max` bayt; boş dizi sonu gösterir
- `Result<opt<string>> readLine()`<br />sıradaki satır, satır sonu olmadan; sonda `null`
- `Result<void> write(data : byte[])`
- `Result<void> seek(position : long)`, `Result<long> position()`<br />bir bayt konumuna git ya da konumu sor
- `Result<void> truncate(size : long)`<br />dosyayı kes ya da uzat
- `Result<void> sync()`<br />veri diske yazılana kadar bekle
- `void close()`<br />iki kez kapatmak bir şey yapmaz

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

- `Result<bool> tryLock()`<br />kilidi alır; başkası tutuyorsa `false`
- `Result<void> lock()`<br />boşalana kadar bekler
- `Result<void> unlock()`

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

- `Result<FileInfo> fileInfo(path : string)`<br />boyut, zaman, izinler ve tür; sembolik bağlantı izlenir
- `Result<FileInfo> linkInfo(path : string)`<br />aynısı bağlantının kendisi için
- `struct FileInfo { size : long; modified : long; mode : int; owner : int; group : int; kind : FileKind; }`
- `enum FileKind { File, Directory, Symlink, Other }`
- `Result<void> setPermissions(path : string, mode : int)`<br />izin bitleri; sekizlik 755, 493 eder
- `bool isExecutable(path : string)`
- `Result<void> setModifiedTime(path : string, milliseconds : long)`
- `Result<void> symlink(target : string, path : string)`<br />**sembolik bağlantı**: başka bir yolu gösteren dosya
- `Result<void> hardLink(target : string, path : string)`<br />aynı dosyaya ikinci bir ad
- `Result<string> readLink(path : string)`<br />bağlantının gösterdiği yer
- `Result<string> realPath(path : string)`<br />bağlantı, `.` ve `..` olmadan tam yol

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

- `Result<void> mkdirAll(path : string)`<br />eksik üst dizinleri de yapar; varsa hata değildir
- `Result<string> createTempFile(prefix : string)`, `Result<string> createTempDirectory(prefix : string)`<br />geçici dizinde yeni ve size özel bir tane; siz silersiniz
- `Result<void> writeFileAtomic(path : string, data : byte[])`<br />içeriği, okuyan hiç yarım dosya görmeyecek biçimde değiştirir
- `Result<DiskSpace> diskSpace(path : string)`<br />`struct DiskSpace { total : long; available : long; }`, bayt cinsinden
- `Result<void> copyDirectory(from_ : string, to : string)`<br />bütün bir dizini kopyalar. `to` henüz **olmamalı**; var olan hedef reddedilir.
- `Result<string[]> glob(pattern : string)`<br />kalıba uyan yollar: `*` tek bir addaki herhangi harfler, `?` tek harf, `[a-z]` kümeden biri, `**` herhangi sayıda dizin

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

- `Result<channel<FileChange>> watch(path : string)`<br />bir dizinin (ya da dosyanın) değişiklikleri, oldukça
- `struct FileChange { path : string; oldPath : opt<string>; kind : FileChangeKind; }`<br />`oldPath`, `Renamed` için eski addır
- `enum FileChangeKind { Created, Changed, Removed, Renamed, Overflow }`<br />`Overflow` değişikliklerin kaybolduğu demektir; dizine yeniden bakın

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
