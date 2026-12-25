---
title: "path"
description: "Dosya yolu metinleriyle çalışın."
tableOfContents:
  maxHeadingLevel: 4
---

`path` modülü yolların **metni** üzerinde çalışır. Diske bakmaz.

Hiçbiri `Result` döndürmez.

## Başvuru

Her ad `"path"`'ten import ister. Hiçbiri diske bakmaz; yalnız [`relative`](/tr/path/#relative) hata verebilir.

**Hata tipleri**: her giriş [hatasının](/tr/errors/) `type` değerini söyler.

### join

```saqut signature
string join(parts : string[])
```

Parçaları `/` ile birleştirip düzenler. Boş parçalar atlanır; mutlak parça öncekileri siler.

**Parametreler**

- **parts** (`string[]`): parçalar

### dirname

```saqut signature
string dirname(path : string)
```

Son addan önceki her şey; yoksa `.`.

**Parametreler**

- **path** (`string`): yol metni

### basename

```saqut signature
string basename(path : string)
```

Yolun son adı.

**Parametreler**

- **path** (`string`): yol metni

### extension

```saqut signature
string extension(path : string)
```

Noktasıyla uzantı: `a.tar.gz` için `.gz`; `.bashrc` için boş.

**Parametreler**

- **path** (`string`): yol metni

### separator

```saqut signature
string separator()
```

Parçalar arasındaki karakter, `/`.

### isAbsolute

```saqut signature
bool isAbsolute(path : string)
```

Yolun kökten başlayıp başlamadığını söyler.

**Parametreler**

- **path** (`string`): yol metni

### normalize

```saqut signature
string normalize(path : string)
```

Yolu derler: yinelenen `/` ve `.` gider, `ad/..` birbirini götürür. Sondaki `/` kalır; tamamen sadeleşen yol `.` olur.

**Parametreler**

- **path** (`string`): yol metni

### split

```saqut signature
string[] split(path : string)
```

Adlar tek tek; baştaki `/` ayrı bir parçadır.

**Parametreler**

- **path** (`string`): yol metni

### relative

```saqut signature
Result<string> relative(
    from_ : string,
    to : string
)
```

Yalnız metne bakarak bir dizinden ötekine yol: `a/b`'den `a/c`'ye `../c`.

**Parametreler**

- **from_** (`string`): başlangıç dizini
- **to** (`string`): hedef

**Hatalar**: Yollardan biri mutlak, öteki değildir ya da `..` arkasındaki ad bilinmez.

**Hata tipi**: `InvalidArgument`.

### stem

```saqut signature
string stem(path : string)
```

Uzantısız son ad: `a/b.tar.gz` için `b.tar`.

**Parametreler**

- **path** (`string`): yol metni

### withExtension

```saqut signature
string withExtension(
    path : string,
    extension_ : string
)
```

Yolu başka uzantıyla verir.

**Parametreler**

- **path** (`string`): yol metni
- **extension_** (`string`): yeni uzantı, noktalı ya da noktasız; boş olursa kaldırır

## İlk örnek

```saqut title="use.sqt"
import { join, dirname, basename, extension, isAbsolute, separator, normalize } from "path";

int main() {
    let file : string = join(["photos", "2026", "cat.png"]);
    print(file);
    print(dirname(file));
    print(basename(file));
    print(extension(file));
    print(isAbsolute(file).toString());
    print(normalize("photos/../photos/cat.png"));
    print(separator());
    return 0;
}
```

```text output
photos/2026/cat.png
photos/2026
cat.png
.png
false
photos/cat.png
/
```

## Adları ayırma ve değiştirme

```saqut title="more.sqt"
import { split, relative, stem, withExtension } from "path";

Result<void> work() {
    print(split("/a/b/c.txt").join(" | "));
    print(relative("a/b", "a/c")?);
    print(stem("a/b.tar.gz"));
    print(withExtension("photos/cat.png", "jpg"));
    print(withExtension("photos/cat.png", ""));
    relative("/a", "b")?;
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
/ | a | b | c.txt
../c
b.tar
photos/cat.jpg
photos/cat
relative "/a" to "b": one path is absolute and the other is not
```
