---
title: "process"
description: "Çalışan programın kendisi, başka programlar ve sinyaller."
tableOfContents:
  maxHeadingLevel: 4
---

**Süreç** (process) çalışan bir programdır. `process` modülü kendi programınızla ilgilenir ve başka programlar başlatır.

## Başvuru

`process` modülünün dışa aktardığı bütün adlar. Metotlar için import gerekmez.

**Hata tipleri**: her giriş [hatasının](/tr/errors/) `type` değerini söyler. "Sistemin nedeni", tipin işletim sisteminin bildirdiği nedene göre seçildiği anlamına gelir (`NotFound`, `AlreadyExists`, `PermissionDenied`, `InvalidArgument`, `Closed`, `ConnectionFailed`, `TimedOut`, `LimitReached`, `Unsupported` ya da `Other`); `e.code` de o nedenin adını tutar, örneğin `"ENOENT"`.

### exec

```saqut signature
Result<ExecResult> exec(
    program : string,
    args : string[]
)
Result<ExecResult> exec(
    program : string,
    args : string[],
    input : byte[]
)
Result<ExecResult> exec(
    program : string,
    args : string[],
    options : ProcessOptions
)
Result<ExecResult> exec(
    program : string,
    args : string[],
    input : byte[],
    options : ProcessOptions
)
```

Bir program çalıştırır ve bitmesini bekler. Ad `PATH` içinde aranır. Kabuk kullanılmaz: her argüman yazıldığı gibi ulaşır.

**Parametreler**

- **program** (`string`): programın adı ya da yolu
- **args** (`string[]`): argümanları
- **input** (`byte[]`): standart girdiden okuyacağı; verilmezse girdi baştan bitmiştir
- **options** (`ProcessOptions`): dizin, ortam ve süre sınırı; bkz. [`ProcessOptions`](/tr/process/#processoptions)

**Dönüş**: bir [`ExecResult`](/tr/process/#execresult). 0 dışındaki çıkış kodu hata değildir.

**Hatalar**

- Program çalıştırılamıyorsa ya da bir seçenek geçersizse.
- Süre (`timeout`) dolduysa; programın yazdıkları kaybolur.

**Hata tipi**: `timeout` dolunca `TimedOut`, hatalı ayar için `InvalidArgument`; öteki durumlarda sistemin nedeni.

### ExecResult

```saqut signature
struct ExecResult {
    code : int;
    output : byte[];
    errorOutput : byte[];
}
```

Biten bir programın verdikleri; [`exec`](/tr/process/#exec) döndürür.

**Alanlar**

- **code** (`int`): çıkış kodu; bir sinyal bitirdiyse 128 artı sinyal numarası
- **output** (`byte[]`): standart çıktıya yazdıkları
- **errorOutput** (`byte[]`): standart hataya yazdıkları

### ProcessOptions

```saqut signature
struct ProcessOptions {
    directory : opt<string>;
    environment : opt<EnvEntry[]>;
    timeout : opt<int>;
}
```

[`exec`](/tr/process/#exec) ve [`startProcess`](/tr/process/#startprocess) için seçenekler. Her alan verilmeyebilir.

**Alanlar**

- **directory** (`opt<string>`): yalnız başlatılan programın çalışma dizini (varsayılan: sizinki)
- **environment** (`opt<EnvEntry[]>`): bütün ortam değişkenleri, [`sys`](/tr/sys/) modülünün `EnvEntry` değerleriyle (varsayılan: sizinki)
- **timeout** (`opt<int>`): milisaniye, 0'dan büyük (varsayılan: yok). Dolunca program ve onun başlattıkları öldürülür. Böyle bir programa terminaldeki `Ctrl+C` ulaşmaz

### startProcess

```saqut signature
Result<Process> startProcess(
    program : string,
    args : string[]
)
Result<Process> startProcess(
    program : string,
    args : string[],
    options : ProcessOptions
)
```

[`exec`](/tr/process/#exec) gibi bir program başlatır ve o çalışırken döner. Program kapattığında iki kanal da kapanır. Yazdıklarını almazsanız bekler.

**Parametreler**

- **program** (`string`): programın adı ya da yolu
- **args** (`string[]`): argümanları
- **options** (`ProcessOptions`): dizin, ortam ve süre sınırı; bkz. [`ProcessOptions`](/tr/process/#processoptions)

**Dönüş**: bir [`Process`](/tr/process/#process).

**Hatalar**: Program çalıştırılamıyorsa ya da bir seçenek geçersizse.

**Hata tipi**: Hatalı ayar için `InvalidArgument`; öteki durumlarda sistemin nedeni.

### Process

```saqut signature
struct Process {
    id : long;
    input : ProcessInput;
    output : channel<byte[]>;
    errorOutput : channel<byte[]>;
}
```

Çalışan bir program; [`startProcess`](/tr/process/#startprocess) yapar. Programınız bitse de yaşamayı sürdürür.

**Alanlar**

- **id** (`long`): kütüphanenin kullandığı sayı; değiştirmeyin
- **input** (`ProcessInput`): standart girdisi
- **output** (`channel<byte[]>`): standart çıktıya yazdıkları, parça parça
- **errorOutput** (`channel<byte[]>`): standart hataya yazdıkları, parça parça

#### Process.kill

```saqut signature
void kill()
```

Programı kesin olarak bitirir (`SIGKILL`). Bitmişse bir şey olmaz.

#### Process.wait

```saqut signature
Result<int> wait()
```

Programın bitmesini bekler.

**Dönüş**: çıkış kodu; bir sinyal bitirdiyse 128 artı sinyal numarası.

**Hatalar**: Seçeneklerdeki süre (`timeout`) dolduysa.

**Hata tipi**: `TimedOut`.

#### Process.pid

```saqut signature
int pid()
```

Sistemin programa verdiği numarayı sorar.

**Dönüş**: numara.

#### Process.isRunning

```saqut signature
bool isRunning()
```

Program henüz bitmedi mi?

**Dönüş**: `true` ya da `false`.

#### Process.signal

```saqut signature
Result<void> signal(number : int)
```

Bu programa sinyal gönderir; onun başlattıklarına değil. Bitmişse bir şey olmaz.

**Parametreler**

- **number** (`int`): sinyal, 1 ile 64 arası

**Hatalar**: Numara 1 ile 64 arasında değilse ya da sistem reddederse.

**Hata tipi**: 1-64 dışındaki sayı için `InvalidArgument`; öteki durumlarda sistemin nedeni.

### ProcessInput

```saqut signature
struct ProcessInput {
    id : long;
}
```

Başlatılan programın standart girdisi; bir [`Process`](/tr/process/#process) değerinin `input` alanı.

**Alanlar**

- **id** (`long`): kütüphanenin kullandığı sayı; değiştirmeyin

#### ProcessInput.write

```saqut signature
Result<void> write(data : byte[])
```

Programın girdisine bayt gönderir. Program okumadıkça bekler.

**Parametreler**

- **data** (`byte[]`): baytlar

**Hatalar**: Girdi kapalıysa ya da program artık okumuyorsa.

**Hata tipi**: Girdi kapalıysa ya da okuyan yoksa `Closed`; öteki durumlarda sistemin nedeni.

#### ProcessInput.close

```saqut signature
void close()
```

Girdiyi bitirir. `sort` gibi bir program bunu bekler.

### exit

```saqut signature
void exit(code : int)
```

Programı bu çıkış koduyla hemen bitirir. Yazdırılanlar dışarı yazılır; öteki thread'ler beklenmez.

**Parametreler**

- **code** (`int`): çıkış kodu

### findProgram

```saqut signature
opt<string> findProgram(name : string)
```

`exec(name, ...)` çağrısının çalıştıracağı programı bulur.

**Parametreler**

- **name** (`string`): program adı; içinde `/` olan ad olduğu gibi alınır

**Dönüş**: yol; çalıştırılabilecek öyle bir program yoksa `null`.

### pid

```saqut signature
int pid()
```

Kendi numaranızı sorar.

**Dönüş**: bu programın süreç numarası.

### parentPid

```saqut signature
int parentPid()
```

Programınızı kimin başlattığını sorar.

**Dönüş**: o sürecin numarası.

### cwd

```saqut signature
Result<string> cwd()
```

Çalışma dizinini sorar. Göreli yollar oradan başlar.

**Dönüş**: yol.

**Hatalar**: Dizin okunamıyorsa, örneğin silinmişse.

**Hata tipi**: Sistemin nedeni.

### chdir

```saqut signature
Result<void> chdir(path : string)
```

Çalışma dizinini değiştirir; programın bütün thread'leri için.

**Parametreler**

- **path** (`string`): yeni dizin

**Hatalar**: Dizine girilemiyorsa.

**Hata tipi**: Sistemin nedeni.

### sendSignal

```saqut signature
Result<void> sendSignal(
    pid : int,
    number : int
)
```

Bir sürece numarasıyla sinyal gönderir. Sistem biten bir sürecin numarasını başkasına vermiş olabilir; kendi başlattığınız program için [`Process.signal`](/tr/process/#processsignal) kullanın.

**Parametreler**

- **pid** (`int`): süreç numarası, 1 ya da daha büyük
- **number** (`int`): sinyal

**Hatalar**: Süreç numarası pozitif değilse, öyle bir süreç yoksa, sinyal geçersizse ya da gönderme izniniz yoksa.

**Hata tipi**: Pozitif olmayan süreç numarası ya da geçersiz sinyal için `InvalidArgument`; öteki durumlarda sistemin nedeni.

### signals

```saqut signature
Result<channel<int>> signals(
    numbers : int[]
)
```

Sinyalleri yakalar. Artık eski işlerini yapmazlar; numaraları, kanal kapanana kadar kanala gelir.

**Parametreler**

- **numbers** (`int[]`): yakalanacak sinyal numaraları

**Dönüş**: bir `channel<int>`.

**Hatalar**: Bir numara sinyal değilse ya da yakalanamıyorsa (`SIGKILL`, `SIGSTOP`).

**Hata tipi**: Sistemin nedeni.

### SIGHUP

```saqut signature
const SIGHUP : int = 1
```

Terminal kapatıldı.

### SIGINT

```saqut signature
const SIGINT : int = 2
```

`Ctrl+C`.

### SIGQUIT

```saqut signature
const SIGQUIT : int = 3
```

`Ctrl+\`.

### SIGKILL

```saqut signature
const SIGKILL : int = 9
```

Süreci hemen bitirir; yakalanamaz.

### SIGUSR1

```saqut signature
const SIGUSR1 : int = 10
```

Kendi kullanımınız için.

### SIGUSR2

```saqut signature
const SIGUSR2 : int = 12
```

Kendi kullanımınız için.

### SIGPIPE

```saqut signature
const SIGPIPE : int = 13
```

Kimsenin okumadığı bir boruya ya da sokete yazma.

### SIGTERM

```saqut signature
const SIGTERM : int = 15
```

Kibarca bitme isteği.

### SIGCHLD

```saqut signature
const SIGCHLD : int = 17
```

Başlatılan bir süreç bitti ya da durdu.

### SIGCONT

```saqut signature
const SIGCONT : int = 18
```

Durdurulmuş süreci sürdürür.

### SIGSTOP

```saqut signature
const SIGSTOP : int = 19
```

Süreci `SIGCONT` gelene kadar durdurur; yakalanamaz.

### SIGWINCH

```saqut signature
const SIGWINCH : int = 28
```

Terminalin boyutu değişti.

## Kendi programınız

Başvuruda: [`exit`](/tr/process/#exit), [`pid`](/tr/process/#pid), [`cwd`](/tr/process/#cwd), [`chdir`](/tr/process/#chdir).

`cwd` ve `chdir`, dizin okunamaz ya da içine girilemezse hata döner.

```saqut title="basic.sqt"
import { pid, cwd, chdir } from "process";
import { mkdir } from "fs";
import { basename } from "path";

Result<void> work() {
    print((pid() > 0).toString());
    mkdir("demo")?;
    chdir("demo")?;
    print(basename(cwd()?));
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
true
demo
```

`exit` yazdırılanları gönderir ve hemen bitirir; diğer thread'leri beklemez.

```saqut title="leave.sqt" exit=3
import { exit } from "process";

int main() {
    print("before");
    exit(3);
    print("after");
    return 0;
}
```

```text output
before
```

## Başka bir program çalıştırmak

Başvuruda: [`exec`](/tr/process/#exec), [`ExecResult`](/tr/process/#execresult).

`exec` programı `PATH`'te arar ve bitene kadar bekler.

- Kabuk (shell) **açmaz**. Her argüman yazıldığı gibi gider; boşluk, `*` ya da `;` bir komuta dönüşemez.
- 0'dan farklı çıkış kodu hata **değildir**; onu `code` alanından okuyun. Programı bir sinyal bitirdiyse `code`, 128 artı sinyal numarasıdır.
- Sonuç yalnız program çalıştırılamazsa hatadır.
- `input` verilmezse çocuk program `/dev/null` okur: girdiyi baştan bitmiş bulur.

```saqut title="exec.sqt"
import { exec, ExecResult } from "process";
import { encode } from "utf8";

Result<void> work() {
    let hello : ExecResult = exec("echo", ["a b", "; ls", "*"])?;
    print((hello.output as string).trim());

    let failed : ExecResult = exec("sh", ["-c", "echo problem >&2; exit 3"])?;
    print(failed.code);
    print((failed.errorOutput as string).trim());

    let none : string[] = [];
    let sorted : ExecResult = exec("sort", none, encode("pear\napple\n"))?;
    print((sorted.output as string).trim());

    exec("no-such-program", none)?;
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
a b ; ls *
3
problem
apple
pear
exec "no-such-program": No such file or directory
```

## Çalışırken çıktıyı okumak

Başvuruda: [`startProcess`](/tr/process/#startprocess).

Öteki program çalışırken geri döner. Bir `Process`'te şunlar vardır:

Başvuruda: [`Process`](/tr/process/#process), [`ProcessInput.write`](/tr/process/#processinputwrite), [`ProcessInput.close`](/tr/process/#processinputclose), [`Process.wait`](/tr/process/#processwait), [`Process.kill`](/tr/process/#processkill).

Girdinin tipi `ProcessInput`'tur; onu bir fonksiyona verirken bu adı yazarsınız:

Başvuruda: [`ProcessInput`](/tr/process/#processinput).

Bilinmesi gerekenler:

- Çıktı satır satır değil, **parça parça** gelir. Bir parçada birkaç satır ya da yarım satır olabilir; satırlara bölmeden önce parçaları birleştirin.
- Her şeyi yazınca `input.close()` çağırın. `sort` gibi bir program girdisinin bitmesini bekler.
- Çıktıyı okumazsanız öteki program bekler; bellek büyümez.

```saqut title="stream.sqt"
import { startProcess, Process } from "process";
import { encode } from "utf8";

Result<void> work() {
    let none : string[] = [];
    let sorter : Process = startProcess("sort", none)?;
    sorter.input.write(encode("pear\n"))?;
    sorter.input.write(encode("apple\n"))?;
    sorter.input.close();

    let text = "";
    for (const part : byte[] in sorter.output) {
        text = text + (part as string);
    }
    print(text.trim());
    print(sorter.wait()?);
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
apple
pear
0
```

Başlatılan program sizinki bitince de çalışmayı sürdürür. Durmasını istiyorsanız `kill` çağırın. Onu başlatan thread panic ile ölünce de öyledir: program öldürülmez, ama boruları kapatılır. Bundan sonra çıktısına yazarsa `SIGPIPE` sinyali onu bitirebilir ([ne olunca ne durur](/tr/what-stops-when/)).

```saqut title="stop.sqt"
import { startProcess, Process } from "process";

Result<void> work() {
    let sleeper : Process = startProcess("sleep", ["30"])?;
    sleeper.kill();
    print(sleeper.wait()?);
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
137
```

## Sinyaller

Başvuruda: [`signals`](/tr/process/#signals).

**Sinyal**, işletim sisteminden gelen bir mesajdır; `Ctrl+C`'nin gönderdiği gibi (numarası 2). `signals([2])` çağrıldıktan sonra `Ctrl+C` artık programı bitirmez: kanal kapatılana kadar kanala 2 sayısı gelir.

```saqut title="signal.sqt"
import { signals, exec, pid, ExecResult } from "process";

Result<void> work() {
    let interrupts : channel<int> = signals([2])?;

    // Here the program sends the signal to itself; Ctrl+C sends the same one.
    let sent : ExecResult = exec("kill", ["-s", "INT", pid() as string])?;

    print(interrupts.receive() ?? -1);
    interrupts.close();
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
2
```

Klavyeyle denemek için `exec` satırını silin, programı çalıştırın ve `Ctrl+C`'ye basın.

## Dizin, ortam ve zaman aşımı

`exec` ve `startProcess` seçenek de alır.

Başvuruda: [`ProcessOptions`](/tr/process/#processoptions), [`exec`](/tr/process/#exec), [`startProcess`](/tr/process/#startprocess).

```saqut title="options.sqt"
import { exec, ExecResult, ProcessOptions } from "process";
import { mkdir } from "fs";

Result<void> work() {
    mkdir("sub")?;
    let options : ProcessOptions = {directory = "sub"};
    let where : ExecResult = exec("pwd", [], options)?;
    print((where.output as string).trim().endsWith("/sub").toString());

    let clean : ProcessOptions = {environment = []};
    let env : ExecResult = exec("env", [], clean)?;
    print(env.output.length);

    let quick : ProcessOptions = {timeout = 100};
    exec("sleep", ["30"], quick)?;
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
true
0
exec "sleep": timed out after 100 ms
```

## Başlatılan programla ilgilenmek

`Process`'in yukarıdakilerden başka üyeleri:

Başvuruda: [`Process.pid`](/tr/process/#processpid), [`Process.isRunning`](/tr/process/#processisrunning), [`Process.signal`](/tr/process/#processsignal).

Diğer işlevler:

Başvuruda: [`sendSignal`](/tr/process/#sendsignal), [`parentPid`](/tr/process/#parentpid), [`findProgram`](/tr/process/#findprogram).

Sinyal numaralarının import edebileceğiniz adları vardır: `SIGHUP`, `SIGINT`, `SIGQUIT`, `SIGKILL`, `SIGUSR1`, `SIGUSR2`, `SIGPIPE`, `SIGTERM`, `SIGCHLD`, `SIGCONT`, `SIGSTOP`, `SIGWINCH`.

```saqut title="signals.sqt"
import { startProcess, sendSignal, parentPid, findProgram, Process, SIGTERM } from "process";

Result<void> work() {
    let sleeper : Process = startProcess("sleep", ["30"])?;
    print((sleeper.pid() > 0).toString());
    print(sleeper.isRunning().toString());
    sleeper.signal(SIGTERM)?;
    print(sleeper.wait()?);
    print(sleeper.isRunning().toString());

    let other : Process = startProcess("sleep", ["30"])?;
    sendSignal(other.pid(), SIGTERM)?;
    print(other.wait()?);

    print((parentPid() > 0).toString());
    print((findProgram("sh") != null).toString());
    print(findProgram("no-such-program") ?? "not found");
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
true
true
143
false
143
true
true
not found
```
