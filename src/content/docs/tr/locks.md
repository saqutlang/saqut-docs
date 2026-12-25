---
title: "Kilitler ve Atomikler"
description: "Birden çok thread'in değiştirdiği veri için mutex ya da atomic kullanın."
---

Bazen birden çok thread'in gerçekten aynı veriyi değiştirmesi gerekir. saQut buna yalnız iki biçimde izin verir; böylece yanlışlıkla olmaz.

## mutex

**Mutex**, yalnız `lock` içinde ulaşılabilen bir değer tutar. İçeride aynı anda tek thread bulunur; diğerleri bekler.

```saqut title="first.sqt"
struct Total {
    value : int;
}

void add(total : mutex<Total>, done : channel<bool>) {
    for (let i = 0; i < 1000; i += 1) {
        lock (total as t) {
            t.value += 1;
        }
    }
    done.send(true);
}

int main() {
    let total : mutex<Total> = mutex<Total>({value = 0});
    let done : channel<bool> = channel<bool>(4);
    for (let i = 0; i < 4; i += 1) {
        spawn add(total, done);
    }
    for (let i = 0; i < 4; i += 1) {
        let ok : bool = done.receive() ?? false;
    }
    lock (total as t) {
        print(t.value);
    }
    return 0;
}
```

```text output
4000
```

- `mutex<Total>({value = 0})` ilk değeriyle kurar.
- `lock (total as t) { ... }` kilitler, değere `t` adını verir ve kapanan `}` ile kilidi açar.
- `t` bloğun dışına çıkarılamaz.

Kilit olmasaydı 4000 toplama birbirinin üzerine yazabilirdi. Kilitle sonuç her zaman 4000'dir. Bloğu kısa tutun: diğer thread'ler onu bekler.

Bir thread `lock` bloğunun içinde panic verirse değer yarım değişmiş olabilir. Mutex o zaman **zehirlenir**: sonraki her `lock` panic verir. Panic verebilecek denetimleri `lock`'tan önce yapın. Bkz. [ne olunca ne durur](/tr/what-stops-when/#lock-içinde-panic).

## atomic

**Atomic**, işlemleri yarıda kesilemeyen tek bir değerdir. Sayaç ve bayrak için kullanılır. `int`, `long`, `uint`, `bool` ve [`decimal`](/tr/decimal/#threadlerle) için vardır.

```saqut title="atomic.sqt"
void visit(counter : atomic<int>, done : channel<bool>) {
    for (let i = 0; i < 1000; i += 1) {
        counter.add(1);
    }
    done.send(true);
}

int main() {
    let counter : atomic<int> = atomic<int>(0);
    let done : channel<bool> = channel<bool>(2);
    spawn visit(counter, done);
    spawn visit(counter, done);
    for (let i = 0; i < 2; i += 1) {
        let ok : bool = done.receive() ?? false;
    }
    print(counter.get());
    return 0;
}
```

```text output
2000
```

İşlemleri `get`, `set`, `add`, `sub` ve `compareExchange(expected, desired)`'dır. Sonuncusu değeri yalnız `expected`'a eşitse değiştirir ve değiştirip değiştirmediğini söyler. `bool`'da `add` ve `sub` yoktur. `decimal`'de `add` ve `sub`, sıradan `decimal` aritmetiği gibi, taşınca panic verir.

```saqut title="ops.sqt"
int main() {
    let a : atomic<int> = atomic<int>(10);
    a.add(5);
    a.sub(3);
    print(a.get());
    print(a.compareExchange(12, 100).toString());
    print(a.compareExchange(12, 200).toString());
    a.set(1);
    print(a.get());
    return 0;
}
```

```text output
12
true
false
1
```

## Genel değişkenler

Fonksiyonların dışındaki bir `let` değişkeni, başlatılan thread'ler kullanamaz. Bunun yerine `mutex` ya da `atomic` verin:

```saqut title="global.sqt"
let total : int = 0;

void add() {
    total += 1;
}

int main() {
    spawn add();
    return 0;
}
```

```text error
global.sqt:4:5: error: global `total` cannot be used by spawned code; use `atomic` or `mutex` [GlobalFromThread]
hint: only a `const` number, bool, string, `atomic`, `mutex` or `shared<T>` is shared between threads; pass a value or a channel
```

Sırada: [sık yapılan thread yanlışları](/tr/thread-mistakes/).
