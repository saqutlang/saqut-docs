---
title: "log"
description: "Zaman damgalı, düzeyli mesajları standart hataya ya da dosyaya yazın."
---

**Log** (günlük), programın ne yaptığını anlatan mesaj listesidir. `log` modülü her mesajın önüne zamanı ve bir **düzey** koyar. Düzey ne kadar ciddi olduğunu söyler: `Debug`, `Info`, `Warn`, `Error`.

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

## Üyeler

- `Logger newLogger(level : LogLevel)`
- `Result<Logger> logToFile(path : string)`<br />dosyaya ekler, yoksa oluşturur; `Info`'dan başlar, renksizdir
- `Result<Logger> logToFile(path : string, level : LogLevel)`
- `Logger with(key : string, value : ...)`
- `void debug(message : string)`, `void info(...)`, `void warn(...)`, `void error(...)`
- `bool isEnabled(level : LogLevel)`<br />bu düzeyde satır yazılır mı? Kimsenin görmeyeceği işi atlamak için
- `void close()`<br />logger'ın (ve `with` ile ondan yapılanların) dosyasını kapatır; standart hata açık kalır

`LogLevel`; `Debug`, `Info`, `Warn`, `Error` değerli bir [enum](/tr/enums/)'dur. `Logger`; `level`, `fields`, `file` ve `colored` alanlı bir [struct](/tr/structs/)'tır.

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
    spawn work(copy log.with("thread", "a"), done);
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

`with` ile yapılmış bir dosya logger'ında, onu saklamasanız bile `copy` yazın: yazmazsanız program `value is still referenced elsewhere` diye durur.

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
