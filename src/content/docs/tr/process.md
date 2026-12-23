---
title: "process"
description: "Çalışan programın kendisi, diğer programlar ve sinyaller."
upcoming: true
---

Bu modülden `exit` bugün çalışıyor; sayfanın geri kalanı henüz çalışmıyor.

**Süreç**, çalışan bir programdır. `process` modülü kendi sürecinizle çalışır ve başkalarını başlatır.

## Kendi programınız

- `void exit(code : int)`<br />programı bu kodla hemen bitirir
- `int pid()`<br />süreç numarası
- `Result<string> cwd()`<br />bulunulan dizin
- `Result<void> chdir(path : string)`<br />dizini değiştirir

`exit` çıktıyı boşaltır ve hemen bitirir; thread'leri beklemez. `cwd` ve `chdir`, dizin okunamaz ya da içine girilemezse hata döner.

```saqut title="basic.sqt"
import { exit, pid, cwd, chdir } from "process";

Result<int> work() {
    print(pid());
    print(cwd()?);
    chdir("/tmp")?;
    print(cwd()?);
    return 0;
}

int main() {
    if ((work() ?? 1) != 0) {
        exit(1);
    }
    return 0;
}
```

## Başka bir program çalıştırmak

- `Result<ExecResult> exec(program : string, args : string[])`
- `Result<ExecResult> exec(program : string, args : string[], input : byte[])`
- `struct ExecResult { code : int; output : byte[]; errorOutput : byte[]; }`

`exec` programı `PATH`'te arar ve bitene kadar bekler. Kabuk **açmaz**: her argüman yazıldığı gibi ulaşır; dosya adındaki boşluk ya da `;` komuta dönüşemez. Sonuç yalnız program başlatılamazsa hatadır. Sıfırdan farklı `code` hata değildir. Büyük girdide `input` alan biçimi kullanın; yazmayı ve okumayı birlikte yürütür.

```saqut title="exec.sqt"
import { exec, ExecResult } from "process";

Result<int> status() {
    let r : ExecResult = exec("git", ["status"])?;
    print(r.output as string);
    print(r.code);
    return r.code;
}

int main() {
    return status() ?? 1;
}
```

## Çıktıyı program çalışırken okumak

- `Result<Process> startProcess(program : string, args : string[])`

Bir `Process`'te şunlar vardır:

| Üye | Nedir |
|---|---|
| `output`, `errorOutput` | `channel<byte[]>`: programın yazdıkları |
| `input.write(data)`, `input.close()` | programın girdisine gönderir |
| `wait()` | çıkış kodu; program sinyalle ölmüşse 128 artı sinyal numarası |
| `kill()` | kesin olarak durdurur (`SIGKILL`) |

Çıktıyı okumazsanız öteki program bekler; bellek büyümez. Başlattığınız program sizinki bitince de çalışmayı sürdürür; durmasını istiyorsanız `kill` çağırın. Hiçbir şey kendiliğinden kapanmaz.

```saqut title="stream.sqt"
import { startProcess, Process } from "process";

Result<int> ping() {
    let p : Process = startProcess("ping", ["-c", "3", "localhost"])?;
    for (const part : byte[] in p.output) {
        print(part as string);
    }
    let code : int = p.wait()?;
    return code;
}

int main() {
    return ping() ?? 1;
}
```

## Sinyaller

- `Result<channel<int>> signals(numbers : int[])`

**Sinyal**, işletim sisteminin gönderdiği bir iletidir; örneğin `Ctrl+C` (numarası 2). `signals` bunları bir kanaldan verir.

```saqut title="signal.sqt"
import { signals } from "process";

Result<int> waitForCtrlC() {
    let interrupts : channel<int> = signals([2])?;
    print("press Ctrl+C");
    let number : int = interrupts.receive() ?? 0;
    print(number);
    return 0;
}

int main() {
    return waitForCtrlC() ?? 1;
}
```
