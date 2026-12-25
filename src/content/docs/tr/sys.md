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

## Değişkenleri değiştirme ve programı bulma

- `struct EnvEntry { name : string; value : string; }`
- `EnvEntry[] allEnv()`<br />bütün ortam değişkenleri, belirli bir sıra yok
- `Result<void> setEnv(name : string, value : string)`<br />bu program ve sonradan başlattıkları için bir değişken koyar
- `Result<void> removeEnv(name : string)`<br />kaldırır; olmayanı kaldırmak hata değildir
- `Result<string> executablePath()`<br />çalışan dosya; `saqut run` ile saqut'un kendisidir

Programınızın içindeki sistem kütüphaneleri, örneğin saat dilimi, programın başlatıldığı değerleri görmeye devam eder.

```saqut title="more.sqt"
import { env, allEnv, setEnv, removeEnv, executablePath, EnvEntry } from "sys";

Result<void> work() {
    setEnv("GREETING", "hello")?;
    print(env("GREETING") ?? "not set");
    let found : bool = false;
    for (const entry : EnvEntry in allEnv()) {
        if (entry.name == "GREETING") {
            found = entry.value == "hello";
        }
    }
    print(found.toString());
    removeEnv("GREETING")?;
    print(env("GREETING") ?? "not set");
    print(basename(executablePath()?) != "");
    setEnv("A=B", "x")?;
    return;
}

int main() {
    work() catch e {
        print(e.message);
    };
    return 0;
}
```

```text error
more.sqt:15:11: error: unknown function `basename` [UndefinedFunction]
  hint: import it: import { basename } from "path";
```
