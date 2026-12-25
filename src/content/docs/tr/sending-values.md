---
title: "Değer Göndermek"
description: "Gönderilen değer alıcıya geçer; kullanmayı sürdürmek için copy ya da share yazın."
---

İki thread aynı veriyi aynı anda değiştirirse sonuç yanlış çıkar. saQut bunu tek bir kuralla önler: **her değerin tek bir sahibi vardır**. Göndermek değeri alıcıya devreder.

```saqut title="first.sqt"
void show(lists : channel<int[]>, done : channel<bool>) {
    let list : int[] = lists.receive() ?? [];
    print("received " + list.toString());
    done.send(true);
}

int main() {
    let lists : channel<int[]> = channel<int[]>(1);
    let done : channel<bool> = channel<bool>(1);
    let numbers : int[] = [1, 2, 3];
    lists.send(numbers);
    spawn show(lists, done);
    let ok : bool = done.receive() ?? false;
    return 0;
}
```

```text output
received [1, 2, 3]
```

`lists.send(numbers)` satırından sonra `numbers` adı kullanılamaz. Buna **taşıma** (move) denir; kopya alınmaz.

## Göndermenin üç yolu

| Yazım | Anlamı | Sonrasında siz |
|---|---|---|
| `send(x)` ya da `send(move x)` | devret | `x`'i kullanamazsınız |
| `send(copy x)` | ayrı bir kopya gönder | `x` sizde kalır, değiştirebilirsiniz |
| `send(share x)` | salt okunur yap, ikiniz de okuyun | `x`'i okursunuz, asla değiştiremezsiniz |

Aynı kurallar `spawn` argümanları için de geçerlidir. Sayılar ve `bool` her zaman kopyalanır.

### copy

```saqut title="copy.sqt"
int main() {
    let lists : channel<int[]> = channel<int[]>(1);
    let numbers : int[] = [1, 2, 3];
    lists.send(copy numbers);
    numbers[0] = 100;

    let got : int[] = lists.receive() ?? [];
    print(numbers.toString());
    print(got.toString());
    return 0;
}
```

```text output
[100, 2, 3]
[1, 2, 3]
```

### share

Alıcı kanalın tipi `channel<shared<T>>` olur. Paylaşılan değer dondurulmuştur: kimse yazamaz.

```saqut title="share.sqt"
struct Settings {
    limit : int;
}

void reader(c : channel<shared<Settings>>, done : channel<bool>) {
    for (const s : shared<Settings> in c) {
        print(s.limit);
    }
    done.send(true);
}

int main() {
    let c : channel<shared<Settings>> = channel<shared<Settings>>(1);
    let done : channel<bool> = channel<bool>(1);
    let settings : Settings = {limit = 5};
    c.send(share settings);
    c.close();
    spawn reader(c, done);
    let ok : bool = done.receive() ?? false;
    print(settings.limit);
    return 0;
}
```

```text output
5
5
```

## Açık dosya ve bağlantılar

Açık bir dosyanın ya da bağlantının da sahibi vardır: onu açan thread. `spawn` ya da `send` ile taşırsanız alan thread sahip olur; `copy` ile sahip değişmez. Bu, bir thread panic verdiğinde önemlidir: yalnız sahip olduğu şeyler kapatılır. Bkz. [ne olunca ne durur](/tr/what-stops-when/#sahibi-kim).

## Sık yapılan yanlışlar

Taşınan değeri kullanmak:

```saqut title="moved.sqt"
int main() {
    let lists : channel<int[]> = channel<int[]>(1);
    let numbers : int[] = [1, 2, 3];
    lists.send(numbers);
    print(numbers.length);
    return 0;
}
```

```text error
moved.sqt:5:11: error: `numbers` is used after it was moved by `send` [UseAfterMove]
hint: write `copy` at the send to keep the value
```

Parametreyi göndermek: onun sahibi fonksiyon değil, çağırandır. `copy job` yazın:

```saqut title="borrowed.sqt"
struct Job {
    name : string;
}

void forward(job : Job, out : channel<Job>) {
    out.send(job);
}

int main() {
    return 0;
}
```

```text error
borrowed.sqt:6:14: error: `job` is borrowed; write `copy job` [SendNotOwned]
```

`share` sonrasında yazmak:

```saqut title="written.sqt"
struct Settings {
    limit : int;
}

int main() {
    let c : channel<shared<Settings>> = channel<shared<Settings>>(1);
    let s : Settings = {limit = 5};
    c.send(share s);
    s.limit = 6;
    return 0;
}
```

```text error
written.sqt:9:5: error: `s` is written after `share` [WriteAfterShare]
hint: `copy` it before sharing to keep a writable value
```

Sınıf nesneleri thread'ler arasında hiç taşınamaz:

```saqut title="klass.sqt"
class Counter {
    public value : int = 0;
}

int main() {
    let c : channel<Counter> = channel<Counter>(1);
    return 0;
}
```

```text error
klass.sqt:6:13: error: class `Counter` cannot be a channel type [NotSendable]
hint: only plain data crosses a thread boundary
klass.sqt:6:32: error: class `Counter` cannot be a channel type [NotSendable]
hint: only plain data crosses a thread boundary
```

Sırada: [kilitler ve atomikler](/tr/locks/).
