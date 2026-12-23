---
title: "terminal"
description: "Programın bir uçbirimde çalışıp çalışmadığını öğrenin."
upcoming: true
---

`terminal` modülünde tek fonksiyon vardır.

```text
bool isTTY()    // bir uçbirime bağlıysa true
```

Dosyaya yazılırken anlamsız olan süslemeleri yazıp yazmamaya karar vermeye yarar.

```c title="use.sqt"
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
