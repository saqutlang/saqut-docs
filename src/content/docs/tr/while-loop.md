---
title: "while Döngüsü"
description: "while, koşul doğru olduğu sürece bloğu yineler."
---

**Döngü** bir bloğu yineler. `while`, koşulu doğru olduğu sürece yineler.

```saqut title="first.sqt"
int main() {
    let count : int = 1;
    while (count <= 3) {
        print(count);
        count += 1;
    }
    print("end");
    return 0;
}
```

```text output
1
2
3
end
```

## Satır satır

1. `count <= 3` koşulu denenir.
2. Doğruysa blok çalışır ve 1. adıma dönülür.
3. Yanlışsa program bloktan sonraki satırdan sürer.

Koşul en başta yanlışsa blok hiç çalışmaz. Blokta koşulu yanlış yapacak bir şey yoksa döngü bitmez; böyle bir programı `Ctrl+C` ile durdurursunuz.

## Kaç tur döneceği bilinmiyorsa

```saqut title="halve.sqt"
int main() {
    let number : int = 100;
    let steps : int = 0;
    while (number > 1) {
        number /= 2;
        steps += 1;
    }
    print(steps);
    return 0;
}
```

```text output
6
```

## Sık yapılan yanlış

Koşuldaki değişkenin değişmesi gerekir, bu yüzden `const` olamaz:

```saqut title="constw.sqt"
int main() {
    const count : int = 0;
    while (count < 3) {
        count += 1;
    }
    return 0;
}
```

```text error
constw.sqt:4:9: error: cannot assign to `count`: it is declared const [AssignToConst]
hint: declare it with `let` if it has to change
```

saQut'ta `do while` döngüsü yoktur. Bloğun en az bir kez çalışması için `while (true)` yazıp döngüden [`break`](/tr/break-continue/) ile çıkın.

## Alıştırma

1'den 10'a kadar olan sayıları toplayın.

<details>
<summary>Yanıt</summary>

```saqut title="ans.sqt"
int main() {
    let n : int = 10;
    let total : int = 0;
    while (n > 0) {
        total += n;
        n -= 1;
    }
    print(total);
    return 0;
}
```

```text output
55
```

</details>

Sırada: [for döngüsü](/tr/for-loop/).
