---
title: "channel, mutex, atomic"
description: "Thread'lerin paylaştığı tiplerin bütün üyeleri."
tableOfContents:
  maxHeadingLevel: 4
---

Bu üç tip [thread'leri](/tr/threads/) birbirine bağlar. Dilin parçasıdırlar, içe aktarma gerekmez. `T`, tuttukları değerin tipidir.

## Başvuru

`channel`, `mutex` ve `atomic` dilin parçasıdır: import gerekmez.

### Channel

```saqut signature
channel<T>(capacity : int)
```

Thread'ler arasında bir kuyruk; `channel<int>(4)` 4 değerlik yere sahiptir, `channel<int>(0)` hiç yer tutmaz, gönderen ve alan buluşur. Tanıtımı [Channel'lar](/tr/channels/) sayfasında.

Salt okunur iki üyesi vardır: bekleyen değer sayısı `length : int` (okuduktan hemen sonra değişebilir) ve `capacity : int`. Channel üzerinde `for..in`, kapanıp boşalana kadar alır.

**Parametreler**

- **capacity** (`int`): kaç değer sığacağı

**Hatalar**: `capacity` negatifse panik verir.

#### Channel.send

```saqut signature
bool send(value : T)
```

Bir değer koyar; channel doluysa bekler.

**Parametreler**

- **value** (`T`): gönderilecek değer

**Dönüş**: Channel kapalıysa `false`.

#### Channel.receive

```saqut signature
opt<T> receive()
```

Bir değer alır; yoksa bekler.

**Dönüş**: Değer; channel kapalı ve boşsa `null`.

#### Channel.onMessage

```saqut signature
void onMessage(callback : void(T))
```

Her değer için çalışacak bir fonksiyon kaydeder; bkz. [onMessage](/tr/on-message/).

**Parametreler**

- **callback** (`void(T)`): fonksiyonunuz

#### Channel.close

```saqut signature
void close()
```

Başka değer gelmeyeceğini bildirir. İçeridekiler yine alınabilir.

### Mutex

```saqut signature
mutex<T>(value : T)
```

Aynı anda yalnız bir thread'in kullanabildiği bir değer. Tanıtımı [Kilitler ve atomikler](/tr/locks/) sayfasında. `lock (m as ad) { ... }` ile kullanılır: ötekileri bekler, blok için değere ad verir, kapanan parantezde kilidi açar.

**Parametreler**

- **value** (`T`): ilk değer

**Hatalar**: Bir thread blok içinde panikle durursa o mutex'teki sonraki `lock` da panik verir.

#### Mutex.lock

```saqut signature
bool lock()
```

`lock` deyiminin ilk adımıdır. Onu çağırmak yerine `lock` yazın.

#### Mutex.get

```saqut signature
opt<T> get()
```

`lock`'un değeri alan adımıdır. Onu çağırmak yerine `lock` yazın.

#### Mutex.unlock

```saqut signature
void unlock(next : T)
```

`lock`'un son adımıdır: değeri saklar ve kilidi açar. Onu çağırmak yerine `lock` yazın.

**Parametreler**

- **next** (`T`): saklanacak değer

### Atomic

```saqut signature
atomic<T>(value : T)
```

Thread'lerin kilitsiz, güvenle değiştirdiği tek değer. `int`, `long`, `uint`, `bool` ve `decimal` için vardır.

**Parametreler**

- **value** (`T`): ilk değer

#### Atomic.get

```saqut signature
T get()
```

O andaki değeri verir.

#### Atomic.set

```saqut signature
void set(next : T)
```

Değeri değiştirir.

**Parametreler**

- **next** (`T`): yeni değer

#### Atomic.compareExchange

```saqut signature
bool compareExchange(
    expected : T,
    desired : T
)
```

Değeri, yalnız `expected`'e eşitse `desired` yapar.

**Parametreler**

- **expected** (`T`): olduğunu düşündüğünüz değer
- **desired** (`T`): yeni değer

**Dönüş**: Değiştirip değiştirmediği.

#### Atomic.add

```saqut signature
void add(amount : T)
```

Değere ekler. `bool`'da yoktur.

**Parametreler**

- **amount** (`T`): eklenecek miktar

**Hatalar**: Taşmada `decimal` her zaman panik verir; `int`, `long` ve `uint` `--debug` ile panik verir, yoksa başa sarar.

#### Atomic.sub

```saqut signature
void sub(amount : T)
```

Değerden çıkarır. `bool`'da yoktur.

**Parametreler**

- **amount** (`T`): çıkarılacak miktar

**Hatalar**: Taşmada `decimal` her zaman panik verir; `int`, `long` ve `uint` `--debug` ile panik verir, yoksa başa sarar.

## Örnekler

### Bir kanal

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

### Bir mutex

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

### Bir atomic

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
