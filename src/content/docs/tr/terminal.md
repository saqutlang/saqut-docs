---
title: "terminal"
description: "Programın bir uçbirimde çalışıp çalışmadığını öğrenin."
---

`terminal` modülünde tek fonksiyon vardır.

- `bool isTTY()`<br />standart çıktı bir uçbirimse true; dosya ya da boruysa false

Dosyaya yazılırken anlamsız olan süslemeleri yazıp yazmamaya karar vermeye yarar.

```saqut title="use.sqt"
import { isTTY } from "terminal";

int main() {
    if (isTTY()) {
        print("running in a terminal");
    } else {
        print("output is redirected");
    }
    return 0;
}
```

```text output
output is redirected
```

Bu, çıktı bir dosyaya ya da başka bir programa giderken görülen sonuçtur: `saqut run use.sqt > out.txt` gibi. Doğrudan uçbirimde çalıştırınca `running in a terminal` yazar.
