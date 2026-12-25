---
title: "sys"
description: "Ortam değişkenleri ve program argümanları."
tableOfContents:
  maxHeadingLevel: 4
---

`sys` modülü programa başlatılırken verilenleri sunar.

**Ortam değişkeni**, işletim sisteminin programlara verdiği adlı bir metindir. Argümanlar `--`'den sonra yazılır.

## Başvuru

Her ad `"sys"`'ten import ister.

**Hata tipleri**: her giriş [hatasının](/tr/errors/) `type` değerini söyler. "Sistemin nedeni", tipin işletim sisteminin bildirdiği nedene göre seçildiği anlamına gelir (`NotFound`, `AlreadyExists`, `PermissionDenied`, `InvalidArgument`, `Closed`, `ConnectionFailed`, `TimedOut`, `LimitReached`, `Unsupported` ya da `Other`); `e.code` de o nedenin adını tutar, örneğin `"ENOENT"`.

### args

```saqut signature
string[] args()
```

Programın argümanları, kendi adı olmadan: `saqut run a.sqt -- x y`, `x`, `y` verir.

### env

```saqut signature
opt<string> env(name : string)
```

Ortam değişkeninin değeri; yoksa `null`. Boş değer `null` değildir.

**Parametreler**

- **name** (`string`): değişken

### EnvEntry

```saqut signature
struct EnvEntry {
    name : string;
    value : string;
}
```

Bir ortam değişkeni.

**Alanlar**

- **name** (`string`): adı
- **value** (`string`): değeri

### allEnv

```saqut signature
EnvEntry[] allEnv()
```

Bütün ortam değişkenleri, belli bir sıra olmadan.

### setEnv

```saqut signature
Result<void> setEnv(
    name : string,
    value : string
)
```

Bu program ve sonradan başlattığı programlar için değişken ayarlar. Program içindeki sistem kütüphaneleri (saat dilimi, ad çözme) başlangıç değerlerini görmeye devam eder.

**Parametreler**

- **name** (`string`): değişken
- **value** (`string`): yeni değer

**Hatalar**: Sistem adı ya da değeri kabul etmez.

**Hata tipi**: İzin verilmeyen ad ya da değer için `InvalidArgument`; öteki durumlarda sistemin nedeni.

### removeEnv

```saqut signature
Result<void> removeEnv(name : string)
```

Değişkeni siler; olmaması hata değildir.

**Parametreler**

- **name** (`string`): değişken

**Hatalar**: Sistem adı kabul etmez.

**Hata tipi**: İzin verilmeyen ad ya da değer için `InvalidArgument`; öteki durumlarda sistemin nedeni.

### executablePath

```saqut signature
Result<string> executablePath()
```

Çalışan dosyanın tam yolu; `saqut run` ile saqut'un kendisidir.

**Hatalar**: Sistem söyleyemez.

**Hata tipi**: Sistemin nedeni.

## İlk örnek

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
    print((executablePath()? != "").toString());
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

```text output
hello
true
not set
true
setEnv "A=B": a variable name must not be empty or contain `=`
```
