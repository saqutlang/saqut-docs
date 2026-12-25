---
title: "spawn"
description: "spawn bir fonksiyonu yeni bir thread olarak başlatır."
---

`spawn` bir fonksiyonu yeni bir thread'de çalıştırır. Çağıran beklemeden devam eder.

```saqut title="first.sqt"
void greet(name : string, done : channel<bool>) {
    print("hello " + name);
    done.send(true);
}

int main() {
    let done : channel<bool> = channel<bool>(1);
    spawn greet("Ada", done);
    let finished : bool = done.receive() ?? false;
    print("main ends");
    return 0;
}
```

```text output
hello Ada
main ends
```

## Satır satır

- `spawn greet("Ada", done);` başına `spawn` yazılmış sıradan bir çağrıdır.
- `done` bir [kanaldır](/tr/channels/): yeni thread içine `true` koyar, `main`'deki `receive()` değer gelene kadar bekler.

Başlatılan fonksiyon en üst düzeyde tanımlı ve `void` döndüren bir fonksiyon olmalıdır. Lambda ya da metot başlatılamaz.

Küçük işte döngü thread'den hızlıdır: [ne zaman spawn kullanmamalı](/tr/thread-mistakes/#ne-zaman-spawn-kullanmamalı).

Yeni thread panic verirse yalnız o biter, `main` sürer: [ne olunca ne durur](/tr/what-stops-when/).

## Birden çok thread

Sonuçlar bir kanaldan döner. Hangi sırayla geleceği belli olmadığı için örnek onları topluyor:

```saqut title="many.sqt"
void square(n : int, results : channel<int>) {
    results.send(n * n);
}

int main() {
    let results : channel<int> = channel<int>(3);
    for (let i = 1; i <= 3; i += 1) {
        spawn square(i, results);
    }
    let total = 0;
    for (let i = 0; i < 3; i += 1) {
        total += results.receive() ?? 0;
    }
    print(total);
    return 0;
}
```

```text output
14
```

## Yeni aldığınız değeri vermek

Bir `Result` ya da `opt` içinden çıkardığınız değer (burada `catch` ile) sizindir; onu `copy` yazmadan bir thread'e verebilirsiniz:

```saqut title="conn.sqt"
struct Conn {
    id : int;
}

Result<Conn> accept(id : int) {
    return {id = id};
}

void serve(c : Conn, done : channel<bool>) {
    print(c.id);
    done.send(true);
}

int main() {
    let done : channel<bool> = channel<bool>(1);
    let c : Conn = accept(7) catch e {
        yield {id = 0};
    };
    spawn serve(c, done);
    let ok : bool = done.receive() ?? false;
    return 0;
}
```

```text output
7
```

Bundan sonra `c` yeni thread'indir, `main` içinde kullanılamaz. Ayrıntısı [değer göndermek](/tr/sending-values/) sayfasında.

## Zaman beklemek

`thread` modülündeki `sleep` yalnız çağıran thread'i, burada en az 50 milisaniye, bekletir:

```saqut title="sleep.sqt"
import { sleep } from "thread";

void late() {
    sleep(50);
    print("late");
}

int main() {
    spawn late();
    print("early");
    return 0;
}
```

```text output
early
late
```

Modülde ayrıca `yieldNow`, `cpuCount`, `setMaxRunning`, `maxRunning` ve `setPreemption` vardır.

## Sık yapılan yanlış

```saqut title="ret.sqt"
int square(n : int) {
    return n * n;
}

int main() {
    spawn square(4);
    return 0;
}
```

```text error
ret.sqt:6:5: error: `spawn` needs a `void` function, `square` returns `int` [SpawnNotVoid]
hint: results come back through a channel
```

## Alıştırma

İki sayıyı toplayan bir thread başlatın ve sonucu `main`'de yazdırın.

<details>
<summary>Yanıt</summary>

```saqut title="ans.sqt"
void add(a : int, b : int, out : channel<int>) {
    out.send(a + b);
}

int main() {
    let out : channel<int> = channel<int>(1);
    spawn add(2, 3, out);
    print(out.receive() ?? 0);
    return 0;
}
```

```text output
5
```

</details>

Sırada: [kanallar](/tr/channels/).
