---
title: "Diziler"
description: "Dizi tipinin bütün üyeleri."
---

`T[]`'in bütün üyeleri. Tanıtımı [Diziler](/tr/arrays/) sayfasında.

## Bakma

| Üye | Verdiği |
|---|---|
| `length` | eleman sayısı |
| `isEmpty()` | boş olup olmadığı |
| `first()`, `last()` | `opt<T>`: boş dizide `null` |
| `contains(x)`, `indexOf(x)` | arama; `indexOf` `opt<int>` verir. Eleman [`Equatable`](/tr/generics/) olmalı |
| `toString()`, `toString(n)` | ilk 100 (ya da `n`) elemanın metni |

```saqut title="read.sqt"
int main() {
    let a : int[] = [4, 1, 3];
    print(a.length);
    print(a.isEmpty().toString());
    print(a.first() ?? -1);
    print(a.last() ?? -1);
    print(a.contains(3).toString());
    print(a.indexOf(3) ?? -1);
    print(a.toString());
    print(a.toString(2));
    return 0;
}
```

```text output
3
false
4
3
true
2
[4, 1, 3]
[4, 1, ... 1 more]
```

## Değiştirme

| Üye | Yaptığı | Hata |
|---|---|---|
| `push(x)` | sona ekler | |
| `pop()` | sondakini çıkarır; `opt<T>` | |
| `insert(i, x)` | `i` indeksinin önüne ekler, `0 <= i <= length` | dışında panic |
| `removeAt(i)` | `i`. elemanı silip döndürür | aralık dışında panic |
| `sort()`, `sortBy(key)` | küçükten büyüğe, eşitlerin sırasını koruyarak | |
| `reverse()`, `fill(x)`, `clear()` | | |

```saqut title="change.sqt"
int main() {
    let a : int[] = [4, 1, 3];
    a.push(2);
    a.insert(0, 9);
    print(a.toString());
    print(a.removeAt(0));
    print(a.pop() ?? -1);
    a.sort();
    print(a.toString());
    a.reverse();
    print(a.toString());
    a.fill(0);
    print(a.toString());
    a.clear();
    print(a.length);
    return 0;
}
```

```text output
[9, 4, 1, 3, 2]
9
2
[1, 3, 4]
[4, 3, 1]
[0, 0, 0]
0
```

## Yeni değer üretme

| Üye | Verdiği | Hata |
|---|---|---|
| `slice(start, stop)` | `start`'tan `stop`'a kadar elemanlar | `0 <= start <= stop <= length` değilse panic |
| `concat(other)` | bu dizi ve ardından `other` | |
| `map(f)`, `filter(f)` | yeni dizi | |
| `find(f)`, `findIndex(f)` | `opt` | |
| `any(f)`, `all(f)`, `count(f)` | `f`'nin kabul ettiği elemanlarla ilgili | |
| `reduce(start, f)` | hepsinden kurulan tek değer | |
| `forEach(f)` | her biri için `f`'yi çalıştırır | |

```saqut title="make.sqt"
int main() {
    let a : int[] = [1, 2, 3, 4];
    print(a.slice(1, 3).toString());
    print(a.concat([5]).toString());
    print(a.map(int(n : int) { return n * 10; }).toString());
    print(a.filter(bool(n : int) { return n % 2 == 0; }).toString());
    print(a.find(bool(n : int) { return n > 1; }) ?? -1);
    print(a.findIndex(bool(n : int) { return n > 1; }) ?? -1);
    print(a.any(bool(n : int) { return n > 3; }).toString());
    print(a.all(bool(n : int) { return n > 3; }).toString());
    print(a.count(bool(n : int) { return n > 1; }));
    print(a.reduce(0, int(sum : int, n : int) { return sum + n; }));
    a.sortBy(int(n : int) { return -n; });
    a.forEach(void(n : int) { print(n); });
    return 0;
}
```

```text output
[2, 3]
[1, 2, 3, 4, 5]
[10, 20, 30, 40]
[2, 4]
2
1
true
false
3
10
4
3
2
1
```

Sabitlerden oluşan bir dizinin üyesi doğrudan da çağrılabilir:

```saqut
int main() {
    print(["a", "b", "c"].join("-"));
    print([1, 2, 3].map(int(n : int) { return n * n; }).toString());
    return 0;
}
```

```text output
a-b-c
[1, 4, 9]
```

Bir üye ya da `for..in` gezerken dizinin eleman sayısını değiştirmek panic verir. `T.create(n)` ve `T.create(n, value)` temel tiplerde dizi kurar; negatif `n` panic verir. `join`, `string[]` üyesidir.
