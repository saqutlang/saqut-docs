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

Ölen thread'in sahip olduğu dosyalar ve bağlantılar kapatılır. Bkz. [ne olunca ne durur](/tr/what-stops-when/).

## Kilit içinde beklemek

Aynı kilidi isteyen diğer thread'ler siz içeride oldukça bekler. Yavaş işi `lock` bloğunun dışında yapın.

## Ne zaman spawn kullanmamalı

Thread hafiftir ama bedava değildir. Başlatmak, ona değer vermek ve yanıtını beklemek zaman alır. `spawn` iki durumda kazandırır:

- thread çoğunlukla **bekliyorsa**: ağı, dosyayı, bir süreyi;
- thread'in **çok hesabı** varsa ve onu yapacak boş bir çekirdek bulunuyorsa.

Başka her yerde düz bir çağrı ya da döngü daha hızlıdır.

| Yapmayın | Çünkü | Bunun yerine |
|---|---|---|
| listenin her elemanı için bir thread başlatmak | iş, başlatma masrafından küçüktür. | tek döngü ya da her biri büyük bir parça alan birkaç thread |
| thread başlatıp hemen onu beklemek | yan yana çalışan bir şey olmaz, yalnız masraf eklenir | fonksiyonu çağırmak |
| çekirdek sayısından çok hesap thread'i başlatmak | aynı çekirdekleri sırayla kullanırlar | çekirdek başına yaklaşık bir tane |
| sınırsız thread başlatmak | her biri yığını için bellek ister ve sistem belli bir sayıya izin verir (birçok Linux'ta yirmi bin kadar); aşılırsa program panikler | sabit sayıda işçi |
| bütün thread'leri aynı kilitte bekletmek | aynı anda yalnız biri çalışır | her birine kendi verisini vermek, sonuçları en sonda toplamak |
| büyük bir değeri `copy` ile göndermek | değerin tamamı kopyalanır | `copy` yazmadan ya da [`share`](/tr/sending-values/) ile göndermek |

Ne kadar fark eder? 4 çekirdekli (8 donanım thread'li) bir dizüstünde ölçüldü:

| İş | Nasıl | Süre |
|---|---|---|
| 100.000 sayının karesi | tek döngü | 0,1 ms'den az |
| | her sayıya bir thread | yaklaşık 500 ms |
| 3.000.000'dan küçük asalları saymak | tek thread | 900 ms |
| | 4 thread | 250 ms |
| | 8 thread | 180 ms |
| | 300.000 thread, her biri on sayı | 2.800 ms |

İkinci işi aynı `spawn` beş kat hızlandırdı da, üç kat yavaşlattı da.

**Sabit sayıda işçi.** Burada dört thread, işleri tek kanaldan alır. Bir milyon iş olsa da thread sayısı dörttür:

```saqut title="pool.sqt"
int countPrimes(first : int, last : int) {
    let found = 0;
    for (let n : int = first; n < last; n += 1) {
        let prime : bool = n > 1;
        for (let d = 2; d * d <= n; d += 1) {
            if (n % d == 0) {
                prime = false;
                break;
            }
        }
        if (prime) {
            found += 1;
        }
    }
    return found;
}

void worker(starts : channel<int>, results : channel<int>) {
    for (const start : int in starts) {
        results.send(countPrimes(start, start + 1000));
    }
}

int main() {
    let starts : channel<int> = channel<int>(20);
    let results : channel<int> = channel<int>(20);
    for (let i = 0; i < 4; i += 1) {
        spawn worker(starts, results);
    }
    for (let i = 0; i < 20; i += 1) {
        starts.send(i * 1000);
    }
    starts.close();
    let total = 0;
    for (let i = 0; i < 20; i += 1) {
        total += results.receive() ?? 0;
    }
    print(total);
    return 0;
}
```

```text output
2262
```

`worker`, `starts` kapanıp boşalınca biter.

Sırada: [bellek](/tr/memory/).
