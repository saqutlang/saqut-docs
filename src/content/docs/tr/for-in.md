---
title: "for..in"
description: "for..in bir dizinin her elemanını ya da bir metnin her harfini sırayla gezer."
---

`for..in`, bir listenin her elemanı için bloğu bir kez çalıştırır. `["apple", "pear"]` gibi bir listeye [dizi](/tr/arrays/) denir.

```saqut title="first.sqt"
int main() {
    let fruits : string[] = ["apple", "pear", "fig"];
    for (const fruit : string in fruits) {
        print(fruit);
    }
    return 0;
}
```

```text output
apple
pear
fig
```

## Satır satır

`for (const fruit : string in fruits)` şöyle okunur: `fruits` içindeki her `string` `fruit` için. Yazılan tip dizinin eleman tipi olmalıdır ve burada her zaman yazılır. Yerel adı değiştirmek isterseniz `const` yerine `let` yazın; dizi yine değişmez.

## Örnekler

```saqut title="total.sqt"
int main() {
    let prices : int[] = [12, 30, 7];
    let total = 0;
    for (const price : int in prices) {
        total += price;
    }
    print(total);
    return 0;
}
```

```text output
49
```

Metin üzerinde `for..in` harfleri tek tek verir:

```saqut title="letters.sqt"
int main() {
    for (const letter : string in "kuş") {
        print(letter);
    }
    return 0;
}
```

```text output
k
u
ş
```

Tip olarak `uint` yazarsanız her harfin sayısını (**kod noktasını**) verir:

```saqut title="codepoints.sqt"
int main() {
    for (const code : uint in "ab") {
        print(code.toString());
    }
    return 0;
}
```

```text output
97
98
```

## Sık yapılan yanlışlar

Yanlış eleman tipi:

```saqut title="wrongtype.sqt"
int main() {
    let prices : int[] = [1, 2];
    for (const price : string in prices) {
        print(price);
    }
    return 0;
}
```

```text error
wrongtype.sqt:3:5: error: the loop variable has type string but the elements are int [TypeMismatch]
hint: write `const price : int`
```

Gezerken eleman sayısını değiştirmek panic verir:

```saqut title="grow.sqt"
int main() {
    let numbers : int[] = [1, 2, 3];
    for (const n : int in numbers) {
        numbers.push(n);
    }
    return 0;
}
```

```text panic
panic: array length changed during for-each at grow.sqt:3:5
```

`for..in` sıra numarası vermez. Sıra numarası gerekiyorsa [`for` döngüsü](/tr/for-loop/) kullanın.

## Alıştırma

`[4, 19, 8, 15]` içindeki en büyük sayıyı bulun.

<details>
<summary>Yanıt</summary>

```saqut title="ans.sqt"
int main() {
    let numbers : int[] = [4, 19, 8, 15];
    let largest : int = numbers[0];
    for (const n : int in numbers) {
        if (n > largest) {
            largest = n;
        }
    }
    print(largest);
    return 0;
}
```

```text output
19
```

</details>

Sırada: [break ve continue](/tr/break-continue/).
