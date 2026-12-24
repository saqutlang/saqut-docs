---
title: "Başka Dilden Gelenler"
description: "try/catch, async/await, thread havuzu, ortak liste ve üçlü işlecin saQut'taki karşılığı."
---

Değişkenler, `if`, döngüler, fonksiyonlar ve sınıflar Java, C#, JavaScript ya da Go'dan bildiğinize çok benzer. Dört şey farklıdır. Bu sayfa her birini bildiğiniz kodun yanında gösterir.

| Sizin yazdığınız | saQut'ta |
|---|---|
| `try` / `catch` / `throw` | [`Result<T>`](/tr/errors/), `?` ve `catch` |
| `async` / `await`, thread havuzu | [`spawn`](/tr/spawn/) |
| ortak liste ve kilit | [kanal](/tr/channels/) |
| `a ? b : c` | [değer veren `if`](/tr/yield/) |
| her değişkende `null` | yalnız [`opt<T>`](/tr/optional/) içinde |
| `static` metot | sınıfın dışında fonksiyon |

## try/catch yerine Result

Java'da:

```java
int half(int n) {
    if (n % 2 != 0) throw new IllegalArgumentException("the number is odd");
    return n / 2;
}

try {
    int q = half(half(6));
} catch (IllegalArgumentException e) {
    System.out.println("failed: " + e.getMessage());
}
```

`half(half(6))` satırında, bunun başarısız olabileceğini söyleyen hiçbir şey yok. saQut'ta bunu tip söyler, hatanın fonksiyondan çıktığı yer de `?` ile işaretlenir:

```saqut title="result.sqt" exit=1
Result<int> half(n : int) {
    if (n % 2 != 0) {
        return Error("the number is odd");
    }
    return n / 2;
}

Result<int> quarter(n : int) {
    let h : int = half(n)?;
    return half(h)?;
}

int main() {
    print(quarter(8) ?? -1);
    let q : int = quarter(6) catch e {
        print("failed: " + e.message);
        return 1;
    };
    print(q);
    return 0;
}
```

```text output
2
failed: the number is odd
```

- `throw` yazılan yerde `return Error("...")` var. Sıradan bir dönüştür, hiçbir yere atlanmaz.
- `?`, "bu başarısız olduysa hatayı beni çağırana döndür" demektir. Java'da bu sessizce olur.
- `catch e { ... }` bir bloğu sarmaz, ait olduğu tek çağrının arkasına yazılır.
- Dizinin dışındaki bir indeks, ele alınacak bir hata değil programdaki bir yanlıştır. **Panic** olur ve yakalanamaz.

## async/await ve thread havuzu yerine spawn

Java'da ve JavaScript'te:

```java
ExecutorService pool = Executors.newFixedThreadPool(2);
Future<Integer> a = pool.submit(() -> load("a"));
Future<Integer> b = pool.submit(() -> load("b"));
System.out.println(a.get() + b.get());
```

```js
const [a, b] = await Promise.all([load("a"), load("b")]);
console.log(a + b);
```

İşletim sisteminin thread'i ağırdır. Bu yüzden Java ve C# programları bir havuz tutar ya da `async` kullanır. saQut'un thread'i **green thread**'dir, onu programın kendisi yönetir (Java 21'in sanal thread'leri de aynı fikirdir). O beklerken çekirdek başka iş yapar. Böylece bekleyen kod da sıradan kod gibi yazılır, hiçbir fonksiyona `async` denmez:

```saqut title="two.sqt"
import { sleep } from "thread";

void load(name : string, results : channel<int>) {
    sleep(20); // stands for waiting on the network
    results.send(name.length * 10);
}

int main() {
    let results : channel<int> = channel<int>(2);
    spawn load("a", results);
    spawn load("bb", results);
    let sum = 0;
    for (let i = 0; i < 2; i += 1) {
        sum += results.receive() ?? 0;
    }
    print(sum);
    return 0;
}
```

```text output
30
```

Bir sunucu her bağlantı için bir thread açabilir. Ama bu, her şey için thread açın demek değildir: küçük işte döngü çok daha hızlıdır. Bakınız: [ne zaman spawn kullanmamalı](/tr/thread-mistakes/#ne-zaman-spawn-kullanmamalı).

## Ortak liste ve kilit yerine kanal

Java'da birçok thread aynı listeye ekler, bu yüzden listenin kilidi olur:

```java
List<Integer> list = Collections.synchronizedList(new ArrayList<>());
// every thread: list.add(value);
```

saQut'ta thread'ler listeyi paylaşmaz. Sonuçlarını gönderirler, bir thread toplar:

```saqut title="collect.sqt"
void work(n : int, results : channel<int>) {
    results.send(n * n);
}

int main() {
    let results : channel<int> = channel<int>(3);
    for (let i = 1; i <= 3; i += 1) {
        spawn work(i, results);
    }
    let list : int[] = [];
    for (let i = 0; i < 3; i += 1) {
        list.push(results.receive() ?? 0);
    }
    print(list.length);
    return 0;
}
```

```text output
3
```

Go biliyorsanız bu, bildiğiniz kanaldır. İki farkı vardır. Gönderilen değer alıcıya geçer, gönderen [`copy`](/tr/sending-values/) yazmadıysa onu artık kullanamaz. `receive()` de bir `opt` verir, kanal kapanınca içi boştur. Thread'lerin gerçekten aynı değeri değiştirmesi gerekiyorsa [kilitler](/tr/locks/) vardır.

## a ? b : c yerine if

```saqut title="choose.sqt"
int main() {
    let age = 20;
    let word : string = if (age >= 18) { yield "adult"; } else { yield "child"; };
    print(word);
    return 0;
}
```

```text output
adult
```

`if`'in değerini `yield` verir. Onsuz da olur: önce değişkeni açıp sıradan bir `if` içinde doldurun. Bakınız: [yield](/tr/yield/).

Sırada: [değişkenler](/tr/variables/).
