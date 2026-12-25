---
title: "log"
description: "Zaman damgalı, düzeyli mesajları standart hataya ya da dosyaya yazın."
tableOfContents:
  maxHeadingLevel: 4
---

**Log** (günlük), programın ne yaptığını anlatan mesaj listesidir. `log` modülü her mesajın önüne zamanı ve bir **düzey** koyar. Düzey ne kadar ciddi olduğunu söyler: `Debug`, `Info`, `Warn`, `Error`.

## Başvuru

`LogLevel`, `Logger`, `newLogger` ve `logToFile` `"log"`'dan import ister; metotlar istemez. Dosyaya yazılamayan satır nedeniyle birlikte standart hataya gider, program sürer.

**Hata tipleri**: her giriş [hatasının](/tr/errors/) `type` değerini söyler. "Sistemin nedeni", tipin işletim sisteminin bildirdiği nedene göre seçildiği anlamına gelir (`NotFound`, `AlreadyExists`, `PermissionDenied`, `InvalidArgument`, `Closed`, `ConnectionFailed`, `TimedOut`, `LimitReached`, `Unsupported` ya da `Other`); `e.code` de o nedenin adını tutar, örneğin `"ENOENT"`.

### newLogger

```saqut signature
Logger newLogger(level : LogLevel)
```

Standart hataya yazan logger. Standart hata terminalse ve `NO_COLOR` ayarlı değilse düzey sözcüğü renklidir.

**Parametreler**

- **level** (`LogLevel`): bunun altındaki satırlar atılır

### logToFile

```saqut signature
Result<Logger> logToFile(path : string)
Result<Logger> logToFile(
    path : string,
    level : LogLevel
)
```

Dosyaya ekleyerek yazan, gerekirse dosyayı oluşturan, renksiz logger.

**Parametreler**

- **path** (`string`): dosya
- **level** (`LogLevel`): varsayılan `Info`

**Hatalar**: Dosya açılamaz.

**Hata tipi**: Sistemin nedeni.

### Logger

```saqut signature
struct Logger {
    level : LogLevel;
    fields : string;
    file : opt<File>;
    colored : bool;
}
```

Satırların nereye ve hangi düzeyden itibaren gideceği. Bir thread'e gönderilebilir.

**Alanlar**

- **level** (`LogLevel`): yazılan en düşük düzey
- **fields** (`string`): [`Logger.with`](/tr/log/#loggerwith)'in biriktirdiği metin
- **file** (`opt<File>`): dosya; standart hata için `null`
- **colored** (`bool`): düzey sözcüğü renkli mi

#### Logger.with

```saqut signature
Logger with(key : string, value : string)
Logger with(key : string, value : int)
Logger with(key : string, value : long)
Logger with(key : string, value : double)
Logger with(key : string, value : bool)
```

Satırları `key=value` ile biten yeni logger; eskisi değişmez.

**Parametreler**

- **key** (`string`): alan adı
- **value** (`string` ya da `int` ya da `long` ya da `double` ya da `bool`): alan değeri

#### Logger.debug

```saqut signature
void debug(message : string)
```

`Debug` düzeyinde bir satır yazar; logger daha yüksekten başlıyorsa yazmaz.

**Parametreler**

- **message** (`string`): satırın metni

#### Logger.info

```saqut signature
void info(message : string)
```

`Info` düzeyinde bir satır yazar; logger daha yüksekten başlıyorsa yazmaz.

**Parametreler**

- **message** (`string`): satırın metni

#### Logger.warn

```saqut signature
void warn(message : string)
```

`Warn` düzeyinde bir satır yazar; logger daha yüksekten başlıyorsa yazmaz.

**Parametreler**

- **message** (`string`): satırın metni

#### Logger.error

```saqut signature
void error(message : string)
```

`Error` düzeyinde bir satır yazar; logger daha yüksekten başlıyorsa yazmaz.

**Parametreler**

- **message** (`string`): satırın metni

#### Logger.isEnabled

```saqut signature
bool isEnabled(level : LogLevel)
```

Bu düzeyde satır yazılıp yazılmayacağını söyler; boşa işi atlamak için.

**Parametreler**

- **level** (`LogLevel`): düzey

#### Logger.close

```saqut signature
void close()
```

Bu logger'ın ve `with` ile ondan üretilenlerin dosyasını kapatır; standart hata açık kalır.

### LogLevel

```saqut signature
enum LogLevel {
    Debug,
    Info,
    Warn,
    Error
}
```

Satırın ciddiyeti.

**Değerler**

- **Debug**: ayrıntı
- **Info**: olağan olaylar
- **Warn**: tuhaf bir durum
- **Error**: hata

## İlk örnek

```saqut fragment title="first.sqt"
import { newLogger, Logger, LogLevel } from "log";

int main() {
    let log : Logger = newLogger(LogLevel.Info);
    log.debug("cache is empty");
    log.info("server started");
    log.with("port", 8080).with("host", "local host").warn("slow request");
    log.error("disk full");
    return 0;
}
```

[Standart hataya](/tr/standard-streams/) yazar:

```text
[2026-12-25T10:20:10Z] INFO  server started
[2026-12-25T10:20:10Z] WARN  slow request port=8080 host="local host"
[2026-12-25T10:20:10Z] ERROR disk full
```

Zaman UTC'dir ve her çalıştırmada farklıdır.

## Satır satır

- `newLogger(LogLevel.Info)` `Info` altındaki her şeyi atan bir logger yapar. `debug` bu yüzden bir şey yazmadı.
- `info`, `warn`, `error` ve `debug` bir satır yazar.
- `with(key, value)` satırları `key=value` ile biten yeni bir logger döndürür. Eski logger değişmez. Değer `string`, `int`, `long`, `double` ya da `bool` olabilir.

Standart hata bir terminalse ve `NO_COLOR` ayarlanmamışsa düzey sözcüğü renklidir.

## Dosyaya yazma

Aşağıdaki örnekler dosyayı geri okuyup zamanı keser; böylece çıktı her seferinde aynıdır.

```saqut title="logfile.sqt"
import { logToFile, Logger, LogLevel } from "log";
import { readFile } from "fs";
import { decode } from "utf8";

Result<void> run() {
    let log : Logger = logToFile("app.log", LogLevel.Debug)?;
    let request : Logger = log.with("user", "ada").with("id", 7);
    log.debug("starting");
    request.info("login");
    request.with("ok", false).with("seconds", 1.5).warn("retry");
    log.error("two\nlines");
    log.close();

    // the first 23 characters are the time, which differs on every run
    let text : string = decode(readFile("app.log")?)?;
    for (const line : string in text.trim().split("\n")) {
        print(line.slice(23, line.length));
    }
    return;
}

int main() {
    run() catch e {
        print(e.message);
        return 1;
    };
    return 0;
}
```

```text output
DEBUG starting
INFO  login user=ada id=7
WARN  retry user=ada id=7 ok=false seconds=1.5
ERROR two\nlines
```

Her çağrı tam olarak bir satır yazar. Mesajdaki satır sonu ve öteki denetim karakterleri `\n` gibi yazılır; dışarıdan gelen bir metin ikinci bir satır uyduramaz. Boşluk içeren değer tırnak içine alınır.

Satır dosyaya yazılamazsa nedeniyle birlikte standart hataya gider ve program sürer.

## Thread'ler

Bir logger başka bir [thread](/tr/threads/)'e verilebilir. Farklı thread'lerin satırları karışmaz. Verdiğiniz logger'ı kullanmaya devam edecekseniz `copy` yazın:

```saqut title="logthread.sqt"
import { logToFile, Logger, LogLevel } from "log";
import { readFile } from "fs";
import { decode } from "utf8";

void work(log : Logger, done : channel<int>) {
    log.info("worker ran");
    done.send(0);
}

Result<void> run() {
    let log : Logger = logToFile("app.log")?;
    print(log.isEnabled(LogLevel.Debug));
    print(log.isEnabled(LogLevel.Error));
    log.debug("not written: the file logger starts at Info");

    let done : channel<int> = channel<int>(1);
    spawn work(log.with("thread", "a"), done);
    done.receive();
    log.close();

    let text : string = decode(readFile("app.log")?)?;
    print(text.trim().slice(23, text.trim().length));
    return;
}

int main() {
    run() catch e {
        print(e.message);
        return 1;
    };
    return 0;
}
```

```text output
false
true
INFO  worker ran thread=a
```
## Sık yapılan yanlış

Günlük dosyasının klasörü var olmalıdır:

```saqut title="logfail.sqt" exit=1
import { logToFile, Logger } from "log";

int main() {
    let log : Logger = logToFile("missing/app.log") catch e {
        print(e.message);
        return 1;
    };
    log.info("never");
    return 0;
}
```

```text output
openAppend "missing/app.log": No such file or directory
```

## Alıştırma

`app=demo` alanlı bir dosya logger'ı yapın, bir uyarı yazın ve zamanı olmadan yazdırın.

<details>
<summary>Cevap</summary>

```saqut title="logans.sqt"
import { logToFile, Logger } from "log";
import { readFile } from "fs";
import { decode } from "utf8";

Result<void> run() {
    let log : Logger = logToFile("demo.log")?.with("app", "demo");
    log.warn("low memory");
    log.close();
    let text : string = decode(readFile("demo.log")?)?.trim();
    print(text.slice(23, text.length));
    return;
}

int main() {
    run() catch e {
        print(e.message);
    };
    return 0;
}
```

```text output
WARN  low memory app=demo
```

</details>

Sırada: [config](/tr/config/).
