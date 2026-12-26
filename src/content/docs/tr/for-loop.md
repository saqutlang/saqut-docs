---
title: "for Döngüsü"
description: "for, sayarak bir bloğu yineler."
---

`for` sayma döngüsüdür: başlangıç, koşul ve adım tek satırda durur.

```saqut title="first.sqt"
int main() {
    for (let i = 1; i <= 3; i += 1) {
        print(i);
    }
    return 0;
}
```

```text output
1
2
3
```

## Satır satır

`for (let i = 1; i <= 3; i += 1)` satırında `;` ile ayrılmış üç parça vardır:

| Parça | Ne zaman çalışır |
|---|---|
| `let i = 1` | döngüden önce bir kez |
| `i <= 3` | her turdan önce; yanlış olunca döngü biter |
| `i += 1` | her turdan sonra |

`i` tam sayı `1` ile başladığı için `int` olur. `let i : int = 1` de yazabilirsiniz.

## Örnekler

```saqut title="table.sqt"
int main() {
    for (let i = 1; i <= 5; i += 1) {
        print("7 x " + i.toString() + " = " + (7 * i).toString());
    }
    return 0;
}
```

```text output
7 x 1 = 7
7 x 2 = 14
7 x 3 = 21
7 x 4 = 28
7 x 5 = 35
```

Döngü içindeki döngü, dıştaki döngünün her turunda baştan sona çalışır:

```saqut title="nested.sqt"
int main() {
    for (let row = 1; row <= 3; row += 1) {
        let line = "";
        for (let col = 1; col <= row; col += 1) {
            line += "*";
        }
        print(line);
    }
    return 0;
}
```

```text output
*
**
***
```

## Döngüyle liste kurmak

Döngü bir [dizi](/tr/arrays/) de verebilir: her `yield` diziye bir eleman ekler ve döngü sürer.

```saqut title="squares.sqt"
int main() {
    let squares : int[] = for (let i = 1; i <= 5; i += 1) {
        yield i * i;
    };
    print(squares.toString());
    return 0;
}
```

```text output
[1, 4, 9, 16, 25]
```

Sondaki `};` işaretindeki `;` unutulmaz, çünkü döngü burada `let squares` satırının parçasıdır. İlk okuyuşta zor gelirse atlayın; ayrıntısı [yield](/tr/yield/) sayfasında.

## Sık yapılan yanlış

Başlıkta tanımlanan değişken yalnız döngünün içinde yaşar:

```saqut title="scope.sqt"
int main() {
    for (let i : int = 0; i < 3; i += 1) {
    }
    print(i);
    return 0;
}
```

```text error
scope.sqt:4:11: error: unknown name `i` [UndefinedName]
```

## Alıştırma

10'dan 0'a kadar çift sayıları yazdırın.

<details>
<summary>Yanıt</summary>

```saqut title="ans.sqt"
int main() {
    for (let i = 10; i >= 0; i -= 2) {
        print(i);
    }
    return 0;
}
```

```text output
10
8
6
4
2
0
```

</details>

Sırada: [for..in](/tr/for-in/).
