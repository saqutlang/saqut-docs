---
title: "decimal"
description: "decimal, para gibi sapmaması gereken ondalıklı sayıları tam olarak tutar."
---

`decimal`, para gibi tam olması gereken tutarlar için bir sayı tipidir.

```saqut title="first.sqt"
int main() {
    let price : decimal = 19.90;
    let total : decimal = price * (3 as decimal);
    print(total.toString());
    return 0;
}
```

```text output
59.7
```

## Satır satır

- `let price : decimal = 19.90;` satırında `decimal` beklendiği için `19.90` tam olarak okunur.
- `3 as decimal` tam sayıyı `decimal`'e çevirir; iki tip kendiliğinden karışmaz.
- `print` `decimal` almaz, bu yüzden `toString()` çağırılır.

## Neden double değil

`double` ondalıklı sayıların çoğunu yaklaşık saklar ve küçük hatalar birikir. `decimal` yazdığınız basamakları saklar:

```saqut title="drift.sqt"
int main() {
    let a : double = 0.1;
    let b : double = 0.2;
    print((a + b).toString());

    let x : decimal = 0.1;
    let y : decimal = 0.2;
    print((x + y).toString());
    return 0;
}
```

```text output
0.30000000000000004
0.3
```

## Sınırlar

`decimal`'de virgülden sonra 18 basamak vardır; iki yönde de yaklaşık 1,7 × 10^20'ye kadar gider.

## Sabitler

`decimal` beklenen yerde noktalı sayı bir `decimal`'dir ve basamak basamak okunur. Başka yerde `double`'dır. Noktadan sonra 18'den çok basamak ya da aralık dışı değer derleme hatasıdır. Üslü yazım da olur: `let x : decimal = 1e3;`. Tam sayı noktasız yazılabilir; `ulong`'a sığmayacak kadar büyük olanı da.

## Bölme keser

`*` ve `/` 18. basamaktan sonrasını atar; yuvarlamaz:

```saqut title="div.sqt"
int main() {
    let one : decimal = 1;
    let three : decimal = 3;
    let third : decimal = one / three;
    print(third.toString());
    print((third * three).toString());
    return 0;
}
```

```text output
0.333333333333333333
0.999999999999999999
```

## Dönüşüm

`decimal` başka sayı tipleriyle karışmaz; `as` yazın:

```saqut title="conv.sqt"
int main() {
    let count : int = 7;
    let d : decimal = count as decimal;
    print(d.toString());

    let measured : double = 0.1;
    print((measured as decimal).toString());

    let price : decimal = 19.75;
    print(price as int);
    print(price as<round> int);
    return 0;
}
```

```text output
7
0.1
19
20
```

`double as decimal`, sayıyı normalde yazdırıldığı biçimiyle alır. NaN, sonsuz ya da sığmayan değer panic verir.

## Yuvarlama

```saqut title="round.sqt"
int main() {
    let tax : decimal = 3.4567;
    print(tax.round(2).toString());
    print(tax.round().toString());
    print(tax.floor().toString());
    print(tax.ceil().toString());
    return 0;
}
```

```text output
3.46
3
3
4
```

## Metinden okuma

`decimal.parse` bir [`Result`](/tr/errors/) döndürür. `text as decimal` geçersiz metinde panic verir.

```saqut title="parse.sqt"
int main() {
    let amount : decimal = decimal.parse("12.50") ?? 0;
    print(amount.toString());
    let bad : decimal = decimal.parse("12,50") ?? 0;
    print(bad.toString());
    return 0;
}
```

```text output
12.5
0
```

`decimal` için `abs`, `min` ve `max`, `math` modülündedir.

## Bir fatura

1000 satır ve %20 KDV. Her satırın vergisi `round(2)` ile kuruşa yuvarlanır. Son satır aynı net toplamın `double` ile hesaplanmış hâlini gösterir; o sapar:

```saqut title="invoice.sqt"
struct Line {
    name : string;
    quantity : int;
    unitPrice : decimal;
}

const VAT_RATE : decimal = 0.20;

decimal net(line : Line) {
    return line.unitPrice * (line.quantity as decimal);
}

int main() {
    let lines : Line[] = [];
    for (let i : int = 0; i < 1000; i += 1) {
        lines.push({name = "item " + i.toString(), quantity = i % 7 + 1, unitPrice = 19.90});
    }

    let netTotal : decimal = 0;
    let taxTotal : decimal = 0;
    for (const line : Line in lines) {
        const amount : decimal = net(line);
        netTotal += amount;
        taxTotal += (amount * VAT_RATE).round(2);
    }

    let inDouble : double = 0.0;
    for (const line : Line in lines) {
        inDouble += 19.90 * (line.quantity as double);
    }

    print("lines: " + lines.length.toString());
    print("net:   " + netTotal.toString());
    print("VAT:   " + taxTotal.toString());
    print("gross: " + (netTotal + taxTotal).toString());
    print("net in double: " + inDouble.toString());
    return 0;
}
```

```text output
lines: 1000
net:   79540.3
VAT:   15908.06
gross: 95448.36
net in double: 79540.30000000019
```

## Thread'lerle

Para çoğu zaman [thread'ler](/tr/threads/) arasında taşınır. Bir [kanal](/tr/channels/) `decimal` taşıyabilir, bir [mutex ya da atomic](/tr/locks/) de onu koruyabilir:

```saqut title="threads.sqt"
void pay(prices : channel<decimal>, total : mutex<decimal>, count : atomic<decimal>) {
    lock (total as sum) {
        sum += 19.90;
    }
    count.add(1);
    prices.send(19.90);
}

int main() {
    let prices : channel<decimal> = channel<decimal>(1);
    let total : mutex<decimal> = mutex<decimal>(0.0);
    let count : atomic<decimal> = atomic<decimal>(0.0);
    spawn pay(prices, total, count);
    let price : decimal = prices.receive() ?? 0.0;
    print(price);
    lock (total as sum) {
        print(sum);
    }
    print(count.get());
    return 0;
}
```

```text output
19.9
19.9
1
```

## Hatalar

Taşma ve sıfıra bölme her zaman panic verir. Yanlış bir para tutarı fark edilmeden kalmamalıdır; bu yüzden `decimal` başa sarmaz.

```saqut title="over.sqt"
int main() {
    let big : decimal = 100000000000000000000;
    let twice : decimal = big + big;
    print(twice.toString());
    return 0;
}
```

```text panic
panic: decimal overflow at over.sqt:3:27
```

```saqut title="mixed.sqt"
int main() {
    let price : decimal = 19.90;
    let count : int = 3;
    let total : decimal = price * count;
    return 0;
}
```

```text error
mixed.sqt:4:27: error: operator `*` needs operands of the same type, found decimal and int [TypeMismatch]
hint: convert one side explicitly with `as`
```
