---
title: "Kanallar"
description: "Kanal, thread'lerin birbirine değer verdiği bir kuyruktur."
---

**Kanal** thread'ler arasındaki bir kuyruktur: bir taraf değer koyar, öteki alır. `channel<int>(2)` `int` taşır ve 2 değerlik yeri vardır.

```saqut title="first.sqt"
void produce(numbers : channel<int>) {
    for (let i : int = 1; i <= 3; i += 1) {
        numbers.send(i * 10);
    }
    numbers.close();
}

int main() {
    let numbers : channel<int> = channel<int>(2);
    spawn produce(numbers);
    for (const n : int in numbers) {
        print(n);
    }
    print("closed");
    return 0;
}
```

```text output
10
20
30
closed
```

## Satır satır

- `send` değeri koyar. Kanal doluysa gönderen bekler.
- Kanal üzerinde `for..in`, kanal kapanıp boşalana kadar değer alır.
- `close` artık değer gelmeyeceğini bildirir.

Kanal bir thread'e verilirken kopyalanmaz: iki taraf aynı kanalı görür.

## send, receive, close

`receive` bir değer alır, yoksa bekler. [`opt<T>`](/tr/optional/) döndürür: `null`, kanalın kapalı ve boş olduğunu gösterir. Kapalı kanalda `send` `false` döndürür. `length` alınmayı bekleyen değer sayısı, `capacity` yer sayısıdır. `length`, okuduktan hemen sonra değişmiş olabilir.

```saqut title="close.sqt"
int main() {
    let box : channel<int> = channel<int>(4);
    print(box.send(1).toString());
    print(box.length);
    print(box.capacity);
    box.close();
    print(box.send(2).toString());
    print(box.receive() ?? -1);
    print(box.receive() ?? -1);
    return 0;
}
```

```text output
true
1
4
false
1
-1
```

Kapasite 0 ise gönderen, biri değeri alana kadar bekler.

## Thread zinciri

```saqut title="pipeline.sqt"
void source(out : channel<string>) {
    out.send("apple");
    out.send("pear");
    out.close();
}

void shout(input : channel<string>, out : channel<string>) {
    for (const word : string in input) {
        out.send(word + "!");
    }
    out.close();
}

int main() {
    let a : channel<string> = channel<string>(1);
    let b : channel<string> = channel<string>(1);
    spawn source(a);
    spawn shout(a, b);
    for (const word : string in b) {
        print(word);
    }
    return 0;
}
```

```text output
apple!
pear!
```

## Sık yapılan yanlışlar

Kimsenin göndermeyeceği bir değeri beklemek. Bütün thread'ler beklemede kalırsa program durur:

```saqut title="dead.sqt"
int main() {
    let c : channel<int> = channel<int>(1);
    print("waiting");
    let v : opt<int> = c.receive();
    return 0;
}
```

```text panic
fatal: all green threads are asleep (deadlock)
```

Yanlış tip:

```saqut title="wrong.sqt"
int main() {
    let c : channel<int> = channel<int>(1);
    c.send("one");
    return 0;
}
```

```text error
wrong.sqt:3:12: error: argument 1 of `send`: expected int, found string [TypeMismatch]
```

## Alıştırma

1'den 5'e kadar gönderip kanalı kapatan bir thread başlatın; değerleri `main`'de toplayın.

<details>
<summary>Yanıt</summary>

```saqut title="ans.sqt"
void worker(n : int, out : channel<int>) {
    for (let i : int = 1; i <= n; i += 1) {
        out.send(i);
    }
    out.close();
}

int main() {
    let out : channel<int> = channel<int>(8);
    spawn worker(5, out);
    let total : int = 0;
    for (const v : int in out) {
        total += v;
    }
    print(total);
    return 0;
}
```

```text output
15
```

</details>

Sırada: [onMessage](/tr/on-message/).
