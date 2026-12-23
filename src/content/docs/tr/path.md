---
title: "path"
description: "Dosya yolu metinleriyle çalışın."
---

`path` modülü yolların **metni** üzerinde çalışır. Diske bakmaz.

- `string join(parts : string[])`<br />parçaları tek yolda birleştirir
- `string normalize(path : string)`<br />yolu sadeleştirir
- `string dirname(path : string)`<br />dizin bölümü
- `string basename(path : string)`<br />son bölüm
- `string extension(path : string)`<br />noktasıyla birlikte uzantı: `.txt`; `a.tar.gz` için `.gz`, `.bashrc` için boş metin
- `bool isAbsolute(path : string)`<br />kökten mi başlıyor
- `string separator()`<br />bölümler arasındaki karakter

Hiçbiri `Result` döndürmez.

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
