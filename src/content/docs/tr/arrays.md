---
title: "Diziler"
description: "Dizi, aynı tipten değerlerin sıralı listesidir."
---

**Dizi**, aynı tipten değerlerin sıralı listesidir. `int[]`, `int` dizisi demektir.

```saqut title="first.sqt"
int main() {
    let numbers : int[] = [10, 20, 30];
    print(numbers[0]);
    print(numbers.length);
    numbers[1] = 25;
    numbers.push(40);
    print(numbers.toString());
    return 0;
}
```

```text output
10
3
[10, 25, 30, 40]
```

## Satır satır

- `[10, 20, 30]` diziyi oluşturur.
- `numbers[0]` ilk **elemandır**. Köşeli parantez içindeki sayı **indekstir** ve 0'dan başlar; son indeks `length - 1` olur.
- `push` sona eleman ekler.

Son elemandan sonra virgül yazılabilir: `[1, 2, 3,]`. Her satıra bir eleman yazarken işe yarar, çünkü yeni satır eklerken üstteki satır değişmez.

```saqut title="comma.sqt"
int main() {
    let cities : string[] = [
        "Ankara",
        "Izmir",
    ];
    print(cities);
    return 0;
}
```

```text output
["Ankara", "Izmir"]
```

## Sık kullanılan işlemler

```saqut title="members.sqt"
int main() {
    let numbers : int[] = [5, 3, 8, 1];
    numbers.sort();
    print(numbers.toString());
    numbers.reverse();
    print(numbers.toString());
    print(numbers.contains(8).toString());
    print(numbers.indexOf(3) ?? -1);
    print(numbers.pop() ?? 0);
    numbers.insert(0, 99);
    print(numbers.removeAt(1));
    print(numbers.toString());
    print(numbers.slice(0, 2).toString());
    return 0;
}
```

```text output
[1, 3, 5, 8]
[8, 5, 3, 1]
true
2
1
8
[99, 5, 3]
[99, 5]
```

| Üye | Ne yapar |
|---|---|
| `length` | eleman sayısı (parantez yazılmaz) |
| `push(x)`, `pop()` | sona ekler, sondan alır |
| `insert(i, x)`, `removeAt(i)` | verilen indekse ekler, oradan siler |
| `first()`, `last()`, `isEmpty()` | değiştirmeden bakar |
| `contains(x)`, `indexOf(x)` | arar |
| `slice(a, b)`, `concat(other)` | parçalardan yeni dizi kurar |
| `sort()`, `reverse()`, `fill(x)`, `clear()` | diziyi yerinde değiştirir |

`indexOf` ve `pop` gibi bir şey bulamayabilen üyeler [`opt`](/tr/optional/) değeri verir; `??` yerine ne kullanılacağını söyler. `map` ve `filter` gibi fonksiyon alan üyeler [lambda](/tr/lambdas/) sayfasında.

## Dizi içinde dizi ve hazır dizi

`T.create(n)`, `n` tane sıfırdan oluşan dizi kurar; `T.create(n, v)` diziyi `v` ile doldurur. Temel tiplerde çalışır.

```saqut title="grid.sqt"
int main() {
    let grid : int[][] = [[1, 2], [3, 4]];
    print(grid[1][0]);
    let zeros : int[] = int.create(3);
    let sevens : int[] = int.create(3, 7);
    print(zeros.toString());
    print(sevens.toString());
    return 0;
}
```

```text output
3
[0, 0, 0]
[7, 7, 7]
```

## Diziler paylaşılır

Diziyi başka bir ada atamak kopyalamaz. İki ad da aynı diziyi gösterir:

```saqut title="shared.sqt"
int main() {
    let a : int[] = [1, 2, 3];
    let b : int[] = a;
    b[0] = 100;
    print(a[0]);
    return 0;
}
```

```text output
100
```

Kopya için `a.slice(0, a.length)` yazın.

## Sık yapılan yanlışlar

Dizinin dışındaki indeks panic verir:

```saqut title="out.sqt"
int main() {
    let numbers : int[] = [10, 20, 30];
    print(numbers[3]);
    return 0;
}
```

```text panic
panic: array index out of bounds at out.sqt:3:11
```

Bütün elemanlar aynı tipte olur:

```saqut title="mixed.sqt"
int main() {
    let values : int[] = [1, "two"];
    return 0;
}
```

```text error
mixed.sqt:2:30: error: array element: expected int, found string [TypeMismatch]
```

## Alıştırma

70, 90 ve 80 notlarının ortalamasını hesaplayın.

<details>
<summary>Yanıt</summary>

```saqut title="ans.sqt"
int main() {
    let grades : int[] = [70, 90, 80];
    let total = 0;
    for (const g : int in grades) {
        total += g;
    }
    print(total / grades.length);
    return 0;
}
```

```text output
80
```

</details>

Sırada: [string işlemleri](/tr/strings/).
