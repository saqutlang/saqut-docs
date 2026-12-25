---
title: "Diziler"
description: "Dizi tipinin bütün üyeleri."
tableOfContents:
  maxHeadingLevel: 4
---

`T[]`'in bütün üyeleri. Tanıtımı [Diziler](/tr/arrays/) sayfasında.

## Başvuru

Dizi üyeleri import istemez. Yalnız [`Pair`](/tr/array-members/#pair) ve [`range`](/tr/array-members/#range) ister: `import { range, Pair } from "array";`. `T`, eleman tipidir.

İkisi daha dilin kendisindedir:

- `length : int`: eleman sayısı.<br />`push(value)`: sona ekler.

Bir üye ya da `for..in` gezerken eleman sayısını değiştirmek panik verir. `T.create(n)` ve `T.create(n, value)` temel tiplerde dizi kurar; negatif `n` panik verir.

Karşılaştıran üyeler elemanların [`Equatable` ya da `Comparable`](/tr/generics/) olmasını ister.

### isEmpty

```saqut signature
bool isEmpty<T>()
```

Dizinin boş olup olmadığını söyler.

### first

```saqut signature
opt<T> first<T>()
```

İlk elemanı verir, boş dizide `null`.

### last

```saqut signature
opt<T> last<T>()
```

Son elemanı verir, boş dizide `null`.

### pop

```saqut signature
opt<T> pop<T>()
```

Son elemanı çıkarıp verir, boş dizide `null`.

### insert

```saqut signature
void insert<T>(index : int, value : T)
```

`value`'yu `index` konumunun önüne koyar; `index == length` sona ekler.

**Parametreler**

- **index** (`int`): konum, 0 ile `length` arası
- **value** (`T`): eklenecek eleman

**Hatalar**: `index` bunun dışındaysa panik verir.

### removeAt

```saqut signature
T removeAt<T>(index : int)
```

`index`'teki elemanı çıkarıp verir.

**Parametreler**

- **index** (`int`): elemanın konumu

**Hatalar**: `index` aralık dışındaysa panik verir.

### indexOf

```saqut signature
opt<int> indexOf<T : Equatable>(wanted : T)
```

İlk `wanted`'ın konumunu verir, yoksa `null`.

**Parametreler**

- **wanted** (`T`): aranan eleman

### contains

```saqut signature
bool contains<T : Equatable>(wanted : T)
```

`wanted`'ın dizide olup olmadığını söyler.

**Parametreler**

- **wanted** (`T`): aranan eleman

### find

```saqut signature
opt<T> find<T>(matches : bool(T))
```

`matches`'in kabul ettiği ilk elemanı verir, yoksa `null`.

**Parametreler**

- **matches** (`bool(T)`): sınamanız; `true` kabul eder

### findIndex

```saqut signature
opt<int> findIndex<T>(matches : bool(T))
```

[`find`](/tr/array-members/#find) gibidir ama konumu verir.

**Parametreler**

- **matches** (`bool(T)`): sınamanız

### filter

```saqut signature
T[] filter<T>(keep : bool(T))
```

`keep`'in kabul ettiği elemanlarla yeni bir dizi verir.

**Parametreler**

- **keep** (`bool(T)`): sınamanız

### map

```saqut signature
U[] map<T, U>(transform : U(T))
```

Her elemana `transform` uygulanmış yeni bir dizi verir.

**Parametreler**

- **transform** (`U(T)`): fonksiyonunuz

### forEach

```saqut signature
void forEach<T>(action : void(T))
```

Her eleman için sırayla `action`'ı çağırır.

**Parametreler**

- **action** (`void(T)`): fonksiyonunuz

### reduce

```saqut signature
A reduce<T, A>(initial : A, step : A(A, T))
```

Tek bir değer kurar: `initial` ile başlar, `step`'i o ana kadarki değer ve her elemanla çağırır.

**Parametreler**

- **initial** (`A`): başlangıç değeri, boş dizide aynen döner
- **step** (`A(A, T)`): fonksiyonunuz

### sort

```saqut signature
void sort<T : Comparable>()
void sort<T>(compare : int(T, T))
```

Dizinin kendisini sıralar; eşit elemanlar sıralarını korur. `compare` verilmezse küçükten büyüğe sıralar.

**Parametreler**

- **compare** (`int(T, T)`): sıranız: negatif ilk argümanın önce geleceğini, 0 eşitliği, pozitif ikincinin önce geleceğini söyler

**Hatalar**: `compare` ile: fonksiyon dizinin uzunluğunu değiştirirse panik verir.

### sortBy

```saqut signature
void sortBy<T, K : Comparable>(key : K(T))
```

Dizinin kendisini, `key`'in her eleman için verdiği değere göre küçükten büyüğe sıralar.

**Parametreler**

- **key** (`K(T)`): sıralanacak değeri verir

### slice

```saqut signature
T[] slice<T>(start : int, stop : int)
```

`start`'tan `stop`'a kadar (`stop` hariç) elemanları yeni bir dizi olarak verir.

**Parametreler**

- **start** (`int`): alınan ilk eleman
- **stop** (`int`): alınmayan ilk eleman

**Hatalar**: `0 <= start <= stop <= length` değilse panik verir.

### join

```saqut signature
string join(separator : string)
```

Bir `string[]`'i, aralarına `separator` koyarak tek metin yapar.

**Parametreler**

- **separator** (`string`): elemanlar arasına konan metin

### toString

```saqut signature
string toString<T>()
string toString<T>(count : int)
```

`[1, 2, 3]` biçiminde metin verir. En çok 100, ya da `count` kadar eleman gösterir; sonra `... N more` yazar.

**Parametreler**

- **count** (`int`): gösterilecek eleman sayısı

### clear

```saqut signature
void clear<T>()
```

Bütün elemanları siler.

### fill

```saqut signature
void fill<T>(value : T)
```

Her elemanı `value` yapar.

**Parametreler**

- **value** (`T`): yeni değer

### any

```saqut signature
bool any<T>(matches : bool(T))
```

`matches`'in en az bir elemanı kabul edip etmediğini söyler; boş dizide `false`.

**Parametreler**

- **matches** (`bool(T)`): sınamanız

### all

```saqut signature
bool all<T>(matches : bool(T))
```

`matches`'in her elemanı kabul edip etmediğini söyler; boş dizide `true`.

**Parametreler**

- **matches** (`bool(T)`): sınamanız

### count

```saqut signature
int count<T>(matches : bool(T))
```

`matches`'in kabul ettiği elemanları sayar.

**Parametreler**

- **matches** (`bool(T)`): sınamanız

### concat

```saqut signature
T[] concat<T>(other : T[])
```

Bu dizinin ardına `other`'ı ekleyip yeni dizi verir.

**Parametreler**

- **other** (`T[]`): sona eklenen dizi

### reverse

```saqut signature
void reverse<T>()
```

Dizinin kendisini ters çevirir.

### swap

```saqut signature
void swap<T>(first : int, second : int)
```

İki elemanın yerini değiştirir.

**Parametreler**

- **first** (`int`): birinin konumu
- **second** (`int`): ötekinin konumu

**Hatalar**: Konum aralık dışındaysa panik verir.

### binarySearch

```saqut signature
opt<int> binarySearch<T : Comparable>(
    wanted : T
)
```

Küçükten büyüğe sıralı dizide hızlı arama. `wanted`'ın ilk konumunu verir, yoksa `null`. Sırasız dizide cevabın anlamı yoktur.

**Parametreler**

- **wanted** (`T`): aranan eleman

### lastIndexOf

```saqut signature
opt<int> lastIndexOf<T : Equatable>(
    wanted : T
)
```

Son `wanted`'ın konumunu verir, yoksa `null`.

**Parametreler**

- **wanted** (`T`): aranan eleman

### findLast

```saqut signature
opt<T> findLast<T>(matches : bool(T))
```

`matches`'in kabul ettiği son elemanı verir, yoksa `null`.

**Parametreler**

- **matches** (`bool(T)`): sınamanız

### equals

```saqut signature
bool equals<T : Equatable>(other : T[])
```

İki dizinin aynı uzunlukta ve aynı sırada eşit elemanlı olup olmadığını söyler.

**Parametreler**

- **other** (`T[]`): karşılaştırılan dizi

### min

```saqut signature
opt<T> min<T : Comparable>()
```

En küçük elemanı verir, boş dizide `null`.

### max

```saqut signature
opt<T> max<T : Comparable>()
```

En büyük elemanı verir, boş dizide `null`.

### minBy

```saqut signature
opt<T> minBy<T, K : Comparable>(key : K(T))
```

`key` değeri en küçük elemanı verir, yoksa `null`.

**Parametreler**

- **key** (`K(T)`): karşılaştırılacak değeri verir

### maxBy

```saqut signature
opt<T> maxBy<T, K : Comparable>(key : K(T))
```

`key` değeri en büyük elemanı verir, yoksa `null`.

**Parametreler**

- **key** (`K(T)`): karşılaştırılacak değeri verir

### sum

```saqut signature
int sum()
uint sum()
long sum()
ulong sum()
double sum()
decimal sum()
```

Sayı dizisinin elemanlarını toplar; boş dizide 0. Taşma `+` gibi davranır.

### take

```saqut signature
T[] take<T>(count : int)
```

İlk `count` elemanı verir, daha azsa hepsini.

**Parametreler**

- **count** (`int`): kaç tane

**Hatalar**: `count` negatifse panik verir.

### skip

```saqut signature
T[] skip<T>(count : int)
```

İlk `count` elemandan sonrakileri verir; daha azsa boş dizi.

**Parametreler**

- **count** (`int`): atlanacak sayı

**Hatalar**: `count` negatifse panik verir.

### chunk

```saqut signature
T[][] chunk<T>(size : int)
```

Diziyi `size` elemanlı parçalara böler; sonuncusu kısa olabilir.

**Parametreler**

- **size** (`int`): bir parçadaki eleman sayısı

**Hatalar**: `size` 1'den küçükse panik verir.

### partition

```saqut signature
T[][] partition<T>(matches : bool(T))
```

İki dizi verir: önce `matches`'in kabul ettikleri, sonra ötekiler.

**Parametreler**

- **matches** (`bool(T)`): sınamanız

### flatMap

```saqut signature
U[] flatMap<T, U>(transform : U[](T))
```

Her eleman için `transform`'u çağırır ve verdiği dizileri birleştirir.

**Parametreler**

- **transform** (`U[](T)`): bir eleman için dizi verir

### distinct

```saqut signature
T[] distinct<T : Equatable>()
```

Tekrarsız elemanları ilk görüldükleri sırayla verir. Çok büyük dizilerde yavaştır.

### Pair

```saqut signature
struct Pair<A, B> {
    first : A;
    second : B;
}
```

İki değer bir arada; [`zip`](/tr/array-members/#zip) verir.

**Alanlar**

- **first** (`A`): bu diziden gelen değer
- **second** (`B`): öteki diziden gelen değer

### zip

```saqut signature
Pair<T, U>[] zip<T, U>(other : U[])
```

İki dizinin elemanlarını yan yana eşler; kısa olanın uzunluğu kadar.

**Parametreler**

- **other** (`U[]`): ikinci dizi

### range

```saqut signature
int[] range(start : int, stop : int)
```

`start`'tan `stop`'a kadar (`stop` hariç) sayıları verir; `stop`, `start`'tan büyük değilse boştur.

**Parametreler**

- **start** (`int`): ilk sayı
- **stop** (`int`): bitiş, dahil değil

## Örnekler

### Bakma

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

### Değiştirme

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

### Yeni değer üretme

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

```saqut title="arr.sqt"
import { range, Pair } from "array";

int main() {
    let a : int[] = [3, 1, 4, 1, 5];
    a.sort(int(x : int, y : int) { return y - x; });
    print(a.toString());
    a.swap(0, 4);
    print(a.toString());
    a.sort();
    print(a.binarySearch(4) ?? -1);
    print(a.lastIndexOf(1) ?? -1);
    print(a.findLast(bool(n : int) { return n < 4; }) ?? -1);
    print(a.equals([1, 1, 3, 4, 5]).toString());
    print(a.min() ?? 0);
    print(a.max() ?? 0);
    print(a.minBy(int(n : int) { return -n; }) ?? 0);
    print(a.maxBy(int(n : int) { return -n; }) ?? 0);
    print(a.sum());
    print(a.take(2).toString());
    print(a.skip(3).toString());
    print(a.chunk(2).length);
    let parts : int[][] = a.partition(bool(n : int) { return n > 2; });
    print(parts[0].toString() + " " + parts[1].toString());
    print(a.flatMap(int[](n : int) { return [n, n]; }).length);
    print(a.distinct().toString());
    let pairs : Pair<int, string>[] = a.zip(["a", "b"]);
    print(pairs[1].first);
    print(pairs[1].second);
    print(range(2, 6).toString());
    return 0;
}
```

```text output
[5, 4, 3, 1, 1]
[1, 4, 3, 1, 5]
3
1
3
true
1
5
5
1
14
[1, 1]
[4, 5]
3
[3, 4, 5] [1, 1]
10
[1, 3, 4, 5]
1
b
[2, 3, 4, 5]
```
