---
title: "path"
description: "Dosya yolu metinleriyle çalışın."
upcoming: true
---

`path` modülü yolların **metni** üzerinde çalışır. Diske bakmaz.

```text
string join(parts : string[])        // parçaları tek yolda birleştirir
string normalize(path : string)      // yolu sadeleştirir
string dirname(path : string)        // dizin bölümü
string basename(path : string)       // son bölüm
string extension(path : string)      // dosya uzantısı
bool   isAbsolute(path : string)     // kökten mi başlıyor
string separator()                   // bölümler arasındaki karakter
```

Hiçbiri `Result` döndürmez.

```c title="use.sqt"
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
