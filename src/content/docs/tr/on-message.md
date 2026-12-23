---
title: "onMessage"
description: "onMessage, kanala gelen her değer için çalışacak bir lambda kaydeder."
---

`receive` thread'i durdurup bekletir. `onMessage` ise "değer gelince şunu çalıştır" der. Bir [lambda](/tr/lambdas/) alır.

```saqut title="first.sqt"
void producer(orders : channel<int>) {
    orders.send(10);
    orders.send(20);
    orders.send(30);
    orders.close();
}

int main() {
    let orders : channel<int> = channel<int>(8);
    let total : int = 0;

    orders.onMessage(void(amount : int) {
        total += amount;
        print(total);
    });

    spawn producer(orders);
    print("main has finished its own work");
    return 0;
}
```

```text output
main has finished its own work
10
30
60
```

## Satır satır

- `onMessage` yalnız lambdayı kaydeder; henüz bir şey çalışmaz.
- Geri çağrı, onu kaydeden thread'de ve o thread'in yapacak işi kalmadığında çalışır: burada `main` döndükten sonra.
- Aynı thread olduğu için lambda `total`'ı kilitsiz değiştirebilir.
- `main` döndükten sonra program, geri çağrısı olan bir kanal açık kaldıkça bekler. **Kanalı kapatın**, yoksa program bitmez.

## Bir örnek daha

```saqut title="two.sqt"
void send(c : channel<string>, text : string) {
    c.send(text);
    c.close();
}

int main() {
    let news : channel<string> = channel<string>(1);
    let count : int = 0;
    news.onMessage(void(text : string) {
        count += 1;
        print(count.toString() + ": " + text);
    });
    spawn send(news, "first news");
    return 0;
}
```

```text output
1: first news
```

## Alıştırma

Bir thread'den 1, 2, 3 gönderin ve her birinin karesini `onMessage` ile yazdırın.

<details>
<summary>Yanıt</summary>

```saqut title="ans.sqt"
void producer(c : channel<int>) {
    for (let i : int = 1; i <= 3; i += 1) {
        c.send(i);
    }
    c.close();
}

int main() {
    let c : channel<int> = channel<int>(3);
    c.onMessage(void(n : int) {
        print(n * n);
    });
    spawn producer(c);
    return 0;
}
```

```text output
1
4
9
```

</details>

Sırada: [değer göndermek](/tr/sending-values/).
