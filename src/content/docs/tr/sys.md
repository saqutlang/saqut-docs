---
title: "sys"
description: "Ortam değişkenleri ve program argümanları."
---

`sys` modülü programa başlatılırken verilenleri sunar.

- `opt<string> env(name : string)`<br />bir ortam değişkeni; tanımlı değilse null
- `string[] args()`<br />programın argümanları; program adı bunların içinde değildir

**Ortam değişkeni**, işletim sisteminin programlara verdiği adlı bir metindir. Argümanlar `--`'den sonra yazılır.

```saqut title="use.sqt"
import { env, args } from "sys";

int main() {
    print(env("SAQUT_EXAMPLE") ?? "not set");
    print(args().length);
    for (const argument : string in args()) {
        print(argument);
    }
    return 0;
}
```

```text output
not set
0
```

Argümanları görmek için onları `--`'den sonra yazarak çalıştırın:

```bash
saqut run use.sqt -- apple "two words"
```

```text
not set
2
apple
two words
```
