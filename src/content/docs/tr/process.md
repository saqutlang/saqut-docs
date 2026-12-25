---
title: "process"
description: "Çalışan programın kendisi, başka programlar ve sinyaller."
---

**Süreç** (process) çalışan bir programdır. `process` modülü kendi programınızla ilgilenir ve başka programlar başlatır.

## Kendi programınız

- `void exit(code : int)`<br />programı hemen bu kodla bitirir
- `int pid()`<br />süreç numarası
- `Result<string> cwd()`<br />çalışma dizini
- `Result<void> chdir(path : string)`<br />onu programın bütün thread'leri için değiştirir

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

- `Result<ExecResult> exec(program : string, args : string[])`
- `Result<ExecResult> exec(program : string, args : string[], input : byte[])`
- `struct ExecResult { code : int; output : byte[]; errorOutput : byte[]; }`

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

- `Result<Process> startProcess(program : string, args : string[])`

Öteki program çalışırken geri döner. Bir `Process`'te şunlar vardır:

| Üye | Nedir |
|---|---|
| `output`, `errorOutput` | `channel<byte[]>`: programın yazdıkları |
| `input.write(data)` | girdisine bayt gönderir; `Result<void>` |
| `input.close()` | girdisini bitirir |
| `wait()` | `Result<int>`: çıkış kodu; sinyalle bittiyse 128 artı sinyal numarası |
| `kill()` | onu kesin durdurur (`SIGKILL`) |

Girdinin tipi `ProcessInput`'tur; onu bir fonksiyona verirken bu adı yazarsınız:

- `struct ProcessInput`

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

- `Result<channel<int>> signals(numbers : int[])`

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

- `struct ProcessOptions { directory : opt<string>; environment : opt<EnvEntry[]>; timeout : opt<int>; }`
- `Result<ExecResult> exec(program : string, args : string[], options : ProcessOptions)`
- `Result<ExecResult> exec(program : string, args : string[], input : byte[], options : ProcessOptions)`
- `Result<Process> startProcess(program : string, args : string[], options : ProcessOptions)`

Her alan boş bırakılabilir. `directory` yalnız başlatılan program içindir. `environment` onun **bütün** ortamıdır (`EnvEntry` [`sys`](/tr/sys/) modülündendir); verilmezse sizinkini alır. `timeout` milisaniyedir: dolunca program ve onun başlattıkları öldürülür; zaman aşımlı bir programa uçbirimdeki `Ctrl+C` ulaşmaz. Zaman aşımından sonra `exec` hata döndürür ve çıktı kaybolur; `startProcess` ile o ana kadar gelen çıktı kalır.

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

- `int pid()`<br />süreç numarası
- `bool isRunning()`<br />henüz bitmedi mi
- `Result<void> signal(number : int)`<br />ona sinyal gönderir; bitmişse bir şey olmaz

Diğer işlevler:

- `Result<void> sendSignal(pid : int, number : int)`<br />numarasıyla bir sürece sinyal gönderir. O süreç bitince numara başkasına verilmiş olabilir; kendi başlattığınız program için `signal` kullanın.
- `int parentPid()`<br />sizi başlatan sürecin numarası
- `opt<string> findProgram(name : string)`<br />`exec`'in çalıştıracağı yol ya da `null`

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
