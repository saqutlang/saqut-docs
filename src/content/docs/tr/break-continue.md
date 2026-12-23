---
title: "break ve continue"
description: "break döngüden çıkar; continue sonraki tura atlar."
---

`break` döngüden çıkar. `continue` içinde bulunulan turun kalanını atlayıp sonraki tura geçer.

```saqut title="first.sqt"
int main() {
    for (let i : int = 1; i <= 10; i += 1) {
        if (i == 2) {
            continue;
        }
        if (i == 5) {
            break;
        }
        print(i);
    }
    return 0;
}
```

```text output
1
3
4
```

`2` `continue` yüzünden yok. `5` ve sonrası `break` yüzünden yazılmadı.

## Ortasından biten döngü

```saqut title="search.sqt"
int main() {
    let attempts : int = 0;
    let number : int = 1;
    while (true) {
        number *= 3;
        attempts += 1;
        if (number > 100) {
            break;
        }
    }
    print(attempts);
    print(number);
    return 0;
}
```

```text output
5
243
```

## İç içe döngüler

İkisi de yalnız en içteki döngüyü etkiler:

```saqut title="nested.sqt"
int main() {
    for (let a : int = 1; a <= 2; a += 1) {
        for (let b : int = 1; b <= 5; b += 1) {
            if (b == 3) {
                break;
            }
            print(a.toString() + "," + b.toString());
        }
    }
    return 0;
}
```

```text output
1,1
1,2
2,1
2,2
```

## Sık yapılan yanlış

```saqut title="outside.sqt"
int main() {
    break;
    return 0;
}
```

```text error
outside.sqt:2:5: error: `break` is only allowed inside a loop [JumpOutsideLoop]
```

## Alıştırma

`[3, -1, 4, -5, 6]` içindeki yalnız negatif olmayan sayıları toplayın.

<details>
<summary>Yanıt</summary>

```saqut title="ans.sqt"
int main() {
    let numbers : int[] = [3, -1, 4, -5, 6];
    let total : int = 0;
    for (const n : int in numbers) {
        if (n < 0) {
            continue;
        }
        total += n;
    }
    print(total);
    return 0;
}
```

```text output
13
```

</details>

Sırada: [yield](/tr/yield/).
