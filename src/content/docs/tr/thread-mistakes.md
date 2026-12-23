---
title: "Sık Yapılan Thread Yanlışları"
description: "Sıra beklemek, kanalı kapatmamak, taşınan değeri kullanmak ve panic veren thread."
---

## Bir sıra beklemek

Burada hangi satırın önce yazılacağını hiçbir şey belirlemez:

```saqut fragment
spawn say("from the thread");
print("from main");
```

Sıra önemliyse thread'i bekleyin:

```saqut title="fixed.sqt"
void say(text : string, done : channel<bool>) {
    print(text);
    done.send(true);
}

int main() {
    let done : channel<bool> = channel<bool>(1);
    spawn say("from the thread", done);
    let ok : bool = done.receive() ?? false;
    print("from main");
    return 0;
}
```

```text output
from the thread
from main
```

## Kapatmayı unutmak

Kanal üzerinde `for..in`, kanal kapanana kadar bekler. Bunu kimse kapatmadığı için bütün thread'ler beklemede kalır:

```saqut title="forgot.sqt"
void produce(c : channel<int>) {
    c.send(1);
}

int main() {
    let c : channel<int> = channel<int>(1);
    spawn produce(c);
    for (const n : int in c) {
        print(n);
    }
    return 0;
}
```

```text panic
fatal: all green threads are asleep (deadlock)
```

Gönderen, her şeyi gönderince `c.close()` çağırmalıdır.

## Verdiğiniz değeri kullanmak

```saqut title="moved.sqt"
struct Job {
    name : string;
}

void run(job : Job) {
    print(job.name);
}

int main() {
    let job : Job = {name = "build"};
    spawn run(job);
    job.name = "test";
    return 0;
}
```

```text error
moved.sqt:12:5: error: `job` is used after it was moved by `spawn` [UseAfterMove]
hint: write `copy` at the send to keep the value
```

Sizde kalsın istiyorsanız `spawn run(copy job)` yazın. Bkz. [değer göndermek](/tr/sending-values/).

## Başka thread'de panic

Panic yalnız olduğu thread'i bitirir. İleti yazılır, `main` sürer. Ölmüş olabilecek bir thread'den yanıt beklemeyin.

```saqut title="dies.sqt" exit=0
void broken(out : channel<int>) {
    let empty : int[] = [];
    out.send(empty[0]);
}

int main() {
    let out : channel<int> = channel<int>(1);
    spawn broken(out);
    print("main goes on");
    return 0;
}
```

```text panic
main goes on
panic: array index out of bounds at dies.sqt:3:14 (thread spawned at dies.sqt:8:5)
```

## Kilit içinde beklemek

Aynı kilidi isteyen diğer thread'ler siz içeride oldukça bekler. Yavaş işi `lock` bloğunun dışında yapın.

Sırada: [bellek](/tr/memory/).
