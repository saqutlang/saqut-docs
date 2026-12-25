---
title: "Ne Olunca Ne Durur"
description: "Hangi olay yalnız bir hata verir, hangisi bir thread'i, hangisi bütün programı bitirir."
---

Bir şey ters gittiğinde üç sonuçtan biri olur:

- **Hata**: kimse durmaz. Fonksiyon size bir [`Result`](/tr/errors/) verir, ne yapacağınıza siz karar verirsiniz.
- **Thread durur**: o [thread](/tr/threads/) **panic** ile biter (panic, programdaki bir yanlış yüzünden yakalanamayan duruştur). Öteki thread'ler sürer.
- **Program durur**: her şey biter. Çıkış kodu (programın sisteme bıraktığı sayı) 101 olur.

| Olay | Sonuç | Nasıl önlenir |
|---|---|---|
| `Result` veren bir iş başarısız: dosya yok, bağlantı koptu, metin sayı değil | hata | `catch`, `?` ya da `??` |
| `spawn` ile açılan thread'de dizi sınırı, sıfıra bölme ya da yığın taşması | yalnız o thread | önce denetleyin: `i < list.length`, `b != 0`, özyinelemeye bir son |
| Aynı thread'in `onMessage` geri çağrısında panic | yalnız o thread, bütün geri çağrılarıyla | aynı |
| `lock` bloğunun içinde panic | o thread; sonra o mutex'i kilitleyen her thread de panic verir | panic verebilecek işi `lock` dışında denetleyin |
| `main`'de ya da `main`'in geri çağrısında panic | bütün program | riskli işi `spawn` ile ayrı thread'e verin |
| `main`, ölen thread'den kanala değer bekliyor | bütün program (kilitlenme) ya da sonsuz bekleme | thread'den `Result` gönderin |
| Ayrı başlattığınız bir program çöker | hata bile değil: çıkış kodu gelir | çıkış kodunu denetleyin |

## Result: program sürer

```saqut title="result.sqt"
import { readFile } from "fs";

int main() {
    let data : byte[] = readFile("missing.txt") catch e {
        print(e.message);
        yield [];
    };
    let n : int = int.parse("x") ?? 0;
    print(n);
    print("still running");
    return 0;
}
```

```text output
readFile "missing.txt": No such file or directory
0
still running
```

## spawn thread'inde panic

İleti yazılır, o thread biter, `main` sürer. Programın çıkış kodu `main`'in döndürdüğü sayı olarak kalır (burada 0). Yani bir thread'in öldüğünü yalnız iletiden anlarsınız.

Dizinin dışına çıkmak:

```saqut title="index.sqt" exit=0
void broken() {
    let empty : int[] = [];
    print(empty[0]);
}

int main() {
    spawn broken();
    print("main goes on");
    return 0;
}
```

```text panic
main goes on
panic: array index out of bounds at index.sqt:3:11 (thread spawned at index.sqt:7:5)
```

Sıfıra bölmek:

```saqut title="div.sqt" exit=0
void broken(by : int) {
    print(10 / by);
}

int main() {
    spawn broken(0);
    print("main goes on");
    return 0;
}
```

```text panic
main goes on
panic: division by zero or INT_MIN / -1 at div.sqt:2:11 (thread spawned at div.sqt:6:5)
```

Yığın taşması. **Yığın**, fonksiyon çağrılarının tutulduğu sınırlı bellektir; kendini durmadan çağıran fonksiyon onu doldurur. Bu iletide bugün satır numarası yerine `<unknown>:0:0` yazar.

```saqut title="stack.sqt" exit=0
int endless(n : int) {
    return endless(n + 1) * 3 + 1;
}

void broken() {
    print(endless(0));
}

int main() {
    spawn broken();
    print("main goes on");
    return 0;
}
```

```text panic
main goes on
panic: stack overflow at <unknown>:0:0 (thread spawned at stack.sqt:10:5)
```

## onMessage geri çağrısında panic

Bir thread'in bütün [`onMessage`](/tr/on-message/) geri çağrıları o thread'e aittir. Biri panic verirse hepsi biter. Burada `words` için kurulan geri çağrı artık çalışmaz:

```saqut title="cb.sqt" exit=0
import { sleep } from "thread";

void listen(numbers : channel<int>, words : channel<string>) {
    words.onMessage(void(word : string) {
        print(word);
    });
    numbers.onMessage(void(i : int) {
        let empty : int[] = [];
        print(empty[i]);
    });
}

int main() {
    let numbers : channel<int> = channel<int>(1);
    let words : channel<string> = channel<string>(1);
    spawn listen(numbers, words);
    numbers.send(0);
    sleep(100);
    words.send("anyone there?");
    words.close();
    numbers.close();
    print("main goes on");
    return 0;
}
```

```text panic
panic: array index out of bounds at cb.sqt:9:15 (thread spawned at cb.sqt:16:5)
main goes on
```

## lock içinde panic

Panic, [`lock`](/tr/locks/) bloğunu yarıda keser; korunan değer yarım kalmış olabilir. Bu yüzden mutex **zehirlenir**: sonraki her `lock` panic verir. Bunu yapan `main` ise program biter.

```saqut title="lock.sqt"
void hold(m : mutex<int>, ready : channel<bool>) {
    lock (m as v) {
        ready.send(true);
        let empty : int[] = [];
        v = empty[0];
    }
}

int main() {
    let m : mutex<int> = mutex<int>(5);
    let ready : channel<bool> = channel<bool>(1);
    spawn hold(m, ready);
    let ok : bool = ready.receive() ?? false;
    lock (m as v) {
        print(v);
    }
    return 0;
}
```

```text panic
panic: array index out of bounds at lock.sqt:5:13 (thread spawned at lock.sqt:12:5)
panic: mutex is poisoned at lock.sqt:14:5
```

## main'de panic: program biter

Öteki thread'in işi yarıda kalır; `slow thread: done` hiç yazılmaz.

```saqut title="main.sqt"
import { sleep } from "thread";

void slow() {
    sleep(1000);
    print("slow thread: done");
}

int main() {
    spawn slow();
    let empty : int[] = [];
    print(empty[0]);
    return 0;
}
```

```text panic
panic: array index out of bounds at main.sqt:11:11
```

## Ölen thread'i beklemek

`main` cevabı bir [kanaldan](/tr/channels/) bekliyor, ama cevabı yazacak thread öldü. Bütün thread'ler beklemedeyse program bunu görür ve **kilitlenme** (herkes birbirini bekliyor) diyerek durur:

```saqut title="dead.sqt"
void average(total : int, count : int, out : channel<int>) {
    out.send(total / count);
}

int main() {
    let out : channel<int> = channel<int>(1);
    spawn average(10, 0, out);
    print(out.receive() ?? 0);
    return 0;
}
```

```text panic
panic: division by zero or INT_MIN / -1 at dead.sqt:2:14 (thread spawned at dead.sqt:7:5)
fatal: all green threads are asleep (deadlock)
```

Bu her zaman böyle bitmez. Başka bir thread ağdan bir şey bekliyorsa (örneğin `accept` içindeki bir sunucu) program durmaz; `main` sonsuza kadar bekler.

Düzeltmesi: yanlış olabilecek durumu `Result` yapıp kanaldan gönderin. Thread ölmez, cevap her zaman gelir.

```saqut title="fixed.sqt"
Result<int> divide(total : int, count : int) {
    if (count == 0) {
        return Error("count is zero");
    }
    return total / count;
}

void average(total : int, count : int, out : channel<Result<int>>) {
    out.send(divide(total, count));
}

int main() {
    let out : channel<Result<int>> = channel<Result<int>>(1);
    spawn average(10, 0, out);
    let answer : Result<int> = out.receive() else {
        return 1;
    };
    let value : int = answer catch e {
        print(e.message);
        yield 0;
    };
    print(value);
    return 0;
}
```

```text output
count is zero
0
```

## Ayrı bir program çökerse

[`process`](/tr/process/) ile başlattığınız program ayrı bir **süreçtir**: kendi belleği vardır. Çökmesi sizinkine dokunmaz. Burada `sh` kendini geçersiz bellek erişimi sinyaliyle (11) öldürür; çıkış kodu 128 + 11 olur.

```saqut title="proc.sqt"
import { exec, ExecResult } from "process";

Result<void> run() {
    let crashed : ExecResult = exec("sh", ["-c", "kill -SEGV $$"])?;
    print(crashed.code);
    print("the program goes on");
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
139
the program goes on
```

## Panic olunca açık şeylere ne olur

Thread panic ile ölünce açtığı ve elinde kalan dosyalar, bağlantılar, sunucular ve HTTP istekleri kapatılır. Karşı taraf sonsuza kadar beklemez:

```saqut title="closes.sqt" exit=0
import { tcpListen, tcpConnect, Listener, Connection } from "net";

void talk(connection : Connection) {
    let data : byte[] = [];
    print(data[0]);
}

Result<void> run() {
    let server : Listener = tcpListen("127.0.0.1", 0)?;
    let client : Connection = tcpConnect("127.0.0.1", server.port, 5000)?;
    let accepted : Connection = server.accept()? else {
        return;
    };
    spawn talk(accepted);
    let answer : byte[] = client.read(100)?;
    if (answer.isEmpty()) {
        print("the connection was closed");
    }
    client.close();
    server.close();
    return;
}

int main() {
    run() catch e {
        print(e.message);
    };
    return 0;
}
```

```text panic
panic: array index out of bounds at closes.sqt:5:11 (thread spawned at closes.sqt:14:5)
the connection was closed
```

Yanıtlanmamış bir HTTP isteğinde istemci hemen `500` (sunucu hatası) alır:

```saqut title="h500.sqt" exit=0
import { httpListen, httpGet, HttpServer, HttpExchange, HttpResponse } from "http";

void handle(exchange : HttpExchange) {
    let names : string[] = [];
    print(names[0]);
}

void serve(server : HttpServer) {
    while (true) {
        let exchange : HttpExchange = server.accept() catch e {
            print(e.message);
            return;
        } else {
            break;
        };
        spawn handle(exchange);
    }
}

Result<void> run() {
    let server : HttpServer = httpListen("127.0.0.1", 0)?;
    spawn serve(copy server);
    let answer : HttpResponse = httpGet("http://127.0.0.1:" + (server.port as string) + "/")?;
    print(answer.status);
    server.close();
    return;
}

int main() {
    run() catch e {
        print(e.message);
    };
    return 0;
}
```

```text panic
panic: array index out of bounds at h500.sqt:5:11 (thread spawned at h500.sqt:16:9)
500
```

### Normal bitişte hiçbir şey kendiliğinden kapanmaz

Thread hatasız biterse açtıkları açık kalır. Kapatmak sizin işinizdir: `close()`. Aşağıda iki thread bir dosyayı kilitler. İlki kapatmaz, ikincisi kapatır; `tryLock` kilidi alıp alamadığını söyler.

```saqut title="normal.sqt"
import { openWrite, File } from "fs";

void forgets(done : channel<bool>) {
    let file : File = openWrite("a.lock") catch e {
        print(e.message);
        done.send(false);
        return;
    };
    file.lock() catch e {
        print(e.message);
    };
    done.send(true);
}

void closes(done : channel<bool>) {
    let file : File = openWrite("b.lock") catch e {
        print(e.message);
        done.send(false);
        return;
    };
    file.lock() catch e {
        print(e.message);
    };
    file.close();
    done.send(true);
}

Result<void> run() {
    let done : channel<bool> = channel<bool>(1);
    spawn forgets(done);
    let first : bool = done.receive() ?? false;
    spawn closes(done);
    let second : bool = done.receive() ?? false;

    let a : File = openWrite("a.lock")?;
    let b : File = openWrite("b.lock")?;
    print(a.tryLock()?);
    print(b.tryLock()?);
    a.close();
    b.close();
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
false
true
```

### Sahibi kim

Panic yalnız **ölen thread'in sahip olduğu** şeyleri kapatır:

- `spawn` ya da `send` ile [taşınan](/tr/sending-values/) (move) dosya ya da bağlantı alan thread'in olur.
- `copy` ile verilen kopya kullanılabilir, ama sahibi değişmez.
- `{id = c.id, ...}` diye elle kurduğunuz struct sahipliği taşımaz. `open...`, `accept` ya da `tcpConnect`'in verdiği değerin kendisini gönderin.

```saqut title="owner.sqt" exit=0
import { openWrite, File } from "fs";

// Takes a file and then panics. The lock on "alive" opens again when this thread is dead.
void crash(file : File, alive : string, ready : channel<bool>) {
    let own : File = openWrite(alive) catch e {
        print(e.message);
        ready.send(false);
        return;
    };
    own.lock() catch e {
        print(e.message);
    };
    ready.send(true);
    let empty : int[] = [];
    print(empty[0]);
}

// Waits until the thread above is dead, then asks whether `path` is still locked.
Result<void> report(label : string, alive : string, path : string, ready : channel<bool>) {
    let started : bool = ready.receive() ?? false;
    let after : File = openWrite(alive)?;
    after.lock()?;
    after.close();

    let other : File = openWrite(path)?;
    if (other.tryLock()?) {
        print(label + ": closed");
    } else {
        print(label + ": still open");
    }
    other.close();
    return;
}

Result<void> run() {
    let ready : channel<bool> = channel<bool>(1);

    let moved : File = openWrite("moved.lock")?;
    moved.lock()?;
    spawn crash(moved, "alive1", ready);
    report("moved", "alive1", "moved.lock", ready)?;

    let copied : File = openWrite("copied.lock")?;
    copied.lock()?;
    spawn crash(copy copied, "alive2", ready);
    report("copied", "alive2", "copied.lock", ready)?;
    copied.close();

    let original : File = openWrite("rebuilt.lock")?;
    original.lock()?;
    let rebuilt : File = {id = original.id, path = original.path};
    spawn crash(rebuilt, "alive3", ready);
    report("rebuilt", "alive3", "rebuilt.lock", ready)?;
    original.close();
    return;
}

int main() {
    run() catch e {
        print(e.message);
    };
    return 0;
}
```

```text panic
panic: array index out of bounds at owner.sqt:15:11 (thread spawned at owner.sqt:40:5)
moved: closed
panic: array index out of bounds at owner.sqt:15:11 (thread spawned at owner.sqt:45:5)
copied: still open
panic: array index out of bounds at owner.sqt:15:11 (thread spawned at owner.sqt:52:5)
rebuilt: still open
```

## Çökmesin istiyorsanız

- Başarısız olabilecek işin `Result`'ını `catch`, `?` ya da `??` ile ele alın.
- Dizi indeksinden önce `length`, bölmeden önce sıfır denetimi yapın; özyinelemenin bir sonu olsun.
- Yanlış girdiyle panic verebilecek işi `main`'de değil, ayrı bir thread'de yapın.
- Cevap bekleyen biri varsa thread'den `Result` gönderin, panic'e bırakmayın.
- `lock` içinde panic verebilecek iş yapmayın.
- Açtığınızı `close()` ile kapatın, ya da başka thread'e taşıyın.
- Güvenmediğiniz ya da çökebilecek bir işi ayrı bir program olarak [`startProcess`](/tr/process/) ile çalıştırın.

Sırada: [bellek](/tr/memory/).
