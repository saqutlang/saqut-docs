---
title: "channel, mutex, atomic"
description: "Thread'lerin paylaştığı tiplerin bütün üyeleri."
---

Bu üç tip [thread'leri](/tr/threads/) birbirine bağlar. Dilin parçasıdırlar, içe aktarma gerekmez. `T`, tuttukları değerin tipidir.

## channel

[Kanallar](/tr/channels/) sayfası bunları tanıtır. `channel<int>(4)` 4 değerlik yeri olan bir kanal oluşturur.

| İmza | Ne yapar |
|---|---|
| `bool send(value : T)` | değeri koyar, kanal doluysa bekler; kanal kapalıysa `false` |
| `opt<T> receive()` | bir değer alır, yoksa bekler; kanal kapalı ve boşsa `null` |
| `void close()` | başka değer gelmeyecek demektir; içindekiler yine alınabilir |
| `void onMessage(callback : void(T))` | her değer için fonksiyonu çağırır; bkz. [onMessage](/tr/on-message/) |
| `length : int` | bekleyen değer sayısı |
| `capacity : int` | kanal oluşturulurken verilen yer |

Bir kanal üzerinde `for..in`, kanal kapanıp boşalana kadar değer alır.

```saqut title="channel.sqt"
void sender(numbers : channel<int>) {
    numbers.send(7);
    numbers.close();
}

int main() {
    let numbers : channel<int> = channel<int>(4);
    print(numbers.send(1).toString());
    numbers.send(2);
    print(numbers.length);
    print(numbers.capacity);
    print(numbers.receive() ?? -1);
    spawn sender(numbers);
    for (const n : int in numbers) {
        print(n);
    }
    print(numbers.send(8).toString());
    return 0;
}
```

```text output
true
2
4
1
2
7
false
```

## mutex

[Kilitler ve atomikler](/tr/locks/) sayfası bunu tanıtır. `mutex<Total>({value = 0})` bir değerin çevresine kilit koyar.

| Biçim | Ne yapar |
|---|---|
| `lock (m as name) { ... }` | içeride başka thread kalmayana kadar bekler, blok boyunca değere ad verir, kapanan süslü parantezde kilidi açar |

Değere başka yoldan ulaşılamaz. Bir thread blok içinde panic ile durursa, aynı mutex üzerindeki sonraki `lock` da panic verir.

```saqut title="mutex.sqt"
struct Total {
    value : int;
}

int main() {
    let total : mutex<Total> = mutex<Total>({value = 1});
    lock (total as t) {
        t.value += 4;
    }
    lock (total as t) {
        print(t.value);
    }
    return 0;
}
```

```text output
5
```

## atomic

`atomic<int>(0)` ilk değeriyle bir atomik oluşturur. `int`, `long`, `uint`, `bool` ve `decimal` için vardır. `decimal` atomikte `add` ya da `sub` taşarsa program panic verir.

| İmza | Ne yapar |
|---|---|
| `T get()` | şu anki değer |
| `void set(next : T)` | değeri değiştirir |
| `void add(amount : T)` | ekler; `bool` için yoktur |
| `void sub(amount : T)` | çıkarır; `bool` için yoktur |
| `bool compareExchange(expected : T, desired : T)` | değer `expected`'a eşitse `desired` yapar; yapıp yapmadığını söyler |

```saqut title="atomic.sqt"
int main() {
    let visits : atomic<int> = atomic<int>(10);
    visits.add(5);
    visits.sub(3);
    print(visits.get());
    print(visits.compareExchange(12, 100).toString());
    print(visits.compareExchange(12, 200).toString());
    visits.set(1);
    print(visits.get());
    let ready : atomic<bool> = atomic<bool>(false);
    ready.set(true);
    print(ready.get().toString());
    return 0;
}
```

```text output
12
true
false
1
true
```
