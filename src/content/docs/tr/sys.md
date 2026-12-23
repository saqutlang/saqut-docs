---
title: "sys"
description: "Ortam değişkenleri ve program argümanları."
upcoming: true
---

`sys` modülü programa başlatılırken verilenleri sunar.

```text
opt<string> env(name : string)    // bir ortam değişkeni; tanımlı değilse null
string[]    args()                // programın argümanları
```

**Ortam değişkeni**, işletim sisteminin programlara verdiği adlı bir metindir. Argümanların `--` sonrasına nasıl yazıldığı [komut sayfasında](/tr/cli/).

```c title="use.sqt"
import { env, args } from "sys";

int main() {
    print(env("HOME") ?? "not set");
    print(args().length);
    return 0;
}
```
