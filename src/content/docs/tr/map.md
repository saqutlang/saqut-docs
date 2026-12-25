---
title: "map ve set"
description: "Map ile anahtardan değeri bulun, Set ile her değeri bir kez tutun."
tableOfContents:
  maxHeadingLevel: 4
---

**Map** (sözlük) değerleri anahtarların altında saklar. `"apple"` anahtarını verirsiniz, onun için saklanan sayıyı alırsınız. **Set** (küme) değerleri tekrarsız saklar. İkisi `map` ve `set` modüllerinden gelir.

## Başvuru

`map` ve `set` modüllerinin dışa aktardığı bütün adlar. Metotlar için import gerekmez. `K` ve `T` bir [anahtar tipi](#hangi-tipler-anahtar-olabilir), `V` herhangi bir tip demektir.

### Entry

```saqut signature
struct Entry<K, V> {
    key : K;
    value : V;
}
```

Bir anahtar ve değeri.

**Alanlar**

- **key** (`K`): anahtar
- **value** (`V`): değer

### MapIterator class

```saqut signature
class MapIterator<K : Hashable, V> {
    MapIterator(
        items_ : opt<Entry<K, V>>[],
        changes_ : long[]
    );
}
```

`for..in` döngüsünün bir map üzerinde kullandığı gezici. [`Map.iterator`](/tr/map/#mapiterator) ile alınır; kendiniz kurmazsınız.

**Parametreler**

- **items_**: kütüphane kullanır
- **changes_**: kütüphane kullanır

#### MapIterator.next

```saqut signature
bool next()
```

Sonraki anahtara geçer.

**Dönüş**: kalmadıysa `false`.

Gezinti başladıktan sonra anahtar eklenip silindiyse panic olur.

#### MapIterator.stale

```saqut signature
bool stale()
```

Gezinti başladıktan sonra anahtar eklendi ya da silindi mi?

**Dönüş**: `true` ya da `false`.

#### MapIterator.key

```saqut signature
K key()
```

Gezicinin durduğu anahtar.

**Dönüş**: anahtar.

#### MapIterator.value

```saqut signature
V value()
```

Gezicinin durduğu değer.

**Dönüş**: değer.

### Map

```saqut signature
class Map<K : Hashable, V> {
    Map();
}
```

Değerleri anahtarlar altında saklar. `new Map<K, V>()` ile kurulur. Anahtarları ilk eklenme sırasıyla tutar.

#### Map.set

```saqut signature
void set(key : K, value : V)
```

Bir değer saklar. Zaten olan anahtar sıradaki yerini korur.

**Parametreler**

- **key** (`K`): anahtar
- **value** (`V`): değer

#### Map.get

```saqut signature
opt<V> get(key : K)
```

Anahtarın değerini bulur.

**Parametreler**

- **key** (`K`): anahtar

**Dönüş**: değer; anahtar yoksa `null` ([opt](/tr/optional/)).

#### Map.getOr

```saqut signature
V getOr(key : K, fallback : V)
```

[`Map.get`](/tr/map/#mapget) gibidir; anahtar yoksa sizin verdiğiniz değeri kullanır.

**Parametreler**

- **key** (`K`): anahtar
- **fallback** (`V`): anahtar yoksa dönecek değer

**Dönüş**: değer ya da `fallback`.

#### Map.has

```saqut signature
bool has(key : K)
```

Anahtar var mı?

**Parametreler**

- **key** (`K`): anahtar

**Dönüş**: `true` ya da `false`.

#### Map.remove

```saqut signature
bool remove(key : K)
```

Anahtarı ve değerini siler.

**Parametreler**

- **key** (`K`): anahtar

**Dönüş**: anahtar yoktuysa `false`.

#### Map.length

```saqut signature
int length()
```

Anahtarları sayar.

**Dönüş**: sayı.

#### Map.clear

```saqut signature
void clear()
```

Her şeyi siler.

#### Map.keys

```saqut signature
K[] keys()
```

Anahtarları sırayla yeni bir diziye kopyalar. Sonradan map'i değiştirmek diziyi değiştirmez.

**Dönüş**: dizi.

#### Map.values

```saqut signature
V[] values()
```

[`Map.keys`](/tr/map/#mapkeys) gibidir, değerler için.

**Dönüş**: dizi.

#### Map.entries

```saqut signature
Entry<K, V>[] entries()
```

[`Map.keys`](/tr/map/#mapkeys) gibidir, çiftler için.

**Dönüş**: bir [`Entry`](/tr/map/#entry) dizisi.

#### Map.forEach

```saqut signature
void forEach(action : void(K, V))
```

Her anahtar ve değerle bir fonksiyon çağırır. İçinde bir anahtarın değerini değiştirebilirsiniz; anahtar ekleyip silemezsiniz, panic olur.

**Parametreler**

- **action** (`void(K, V)`): çağrılacak fonksiyon

#### Map.iterator

```saqut signature
MapIterator<K, V> iterator()
```

`for..in` döngüsünün kullandığı geziciyi yapar. Çağırmanız gerekmez.

**Dönüş**: bir [`MapIterator`](/tr/map/#mapiterator-class).

### mapOf

```saqut signature
Map<K, V> mapOf<K : Hashable, V>(
    entries : Entry<K, V>[]
)
```

Çiftlerden bir map kurar. Yinelenen anahtar ilk yerini ve son değerini alır.

**Parametreler**

- **entries** (`Entry<K, V>[]`): çiftler

**Dönüş**: bir `Map<K, V>`.

### SetIterator class

```saqut signature
class SetIterator<T : Hashable> {
    SetIterator(
        walk_ : MapIterator<T, bool>
    );
}
```

`for..in` döngüsünün bir set üzerinde kullandığı gezici. [`Set.iterator`](/tr/map/#setiterator) ile alınır; kendiniz kurmazsınız.

**Parametreler**

- **walk_**: kütüphane kullanır

#### SetIterator.next

```saqut signature
bool next()
```

Sonraki değere geçer.

**Dönüş**: kalmadıysa `false`.

Gezinti başladıktan sonra değer eklenip silindiyse panic olur.

#### SetIterator.stale

```saqut signature
bool stale()
```

Gezinti başladıktan sonra değer eklendi ya da silindi mi?

**Dönüş**: `true` ya da `false`.

#### SetIterator.value

```saqut signature
T value()
```

Gezicinin durduğu değer.

**Dönüş**: değer.

### Set class

```saqut signature
class Set<T : Hashable> {
    Set();
}
```

Her değeri bir kez, eklenme sırasıyla tutar. `new Set<T>()` ile kurulur.

#### Set.add

```saqut signature
bool add(value : T)
```

Bir değer ekler.

**Parametreler**

- **value** (`T`): değer

**Dönüş**: zaten varsa `false`.

#### Set.has

```saqut signature
bool has(value : T)
```

Değer var mı?

**Parametreler**

- **value** (`T`): değer

**Dönüş**: `true` ya da `false`.

#### Set.remove

```saqut signature
bool remove(value : T)
```

Bir değeri siler.

**Parametreler**

- **value** (`T`): değer

**Dönüş**: yoktuysa `false`.

#### Set.length

```saqut signature
int length()
```

Değerleri sayar.

**Dönüş**: sayı.

#### Set.clear

```saqut signature
void clear()
```

Her şeyi siler.

#### Set.items

```saqut signature
T[] items()
```

Değerleri sırayla yeni bir diziye kopyalar.

**Dönüş**: dizi.

#### Set.iterator

```saqut signature
SetIterator<T> iterator()
```

`for..in` döngüsünün kullandığı geziciyi yapar.

**Dönüş**: bir [`SetIterator`](/tr/map/#setiterator-class).

#### Set.union

```saqut signature
Set<T> union(other : Set<T>)
```

İki setten herhangi birindeki değerler.

**Parametreler**

- **other** (`Set<T>`): ikinci set

**Dönüş**: yeni bir set; iki girdi de değişmez.

#### Set.intersect

```saqut signature
Set<T> intersect(other : Set<T>)
```

İki sette de olan değerler.

**Parametreler**

- **other** (`Set<T>`): ikinci set

**Dönüş**: yeni bir set.

#### Set.subtract

```saqut signature
Set<T> subtract(other : Set<T>)
```

Bu setin ötekinde olmayan değerleri.

**Parametreler**

- **other** (`Set<T>`): ikinci set

**Dönüş**: yeni bir set.

### setOf

```saqut signature
Set<T> setOf<T : Hashable>(items : T[])
```

Bir diziden set kurar. Yinelenen değerler bir kez tutulur.

**Parametreler**

- **items** (`T[]`): değerler

**Dönüş**: bir `Set<T>`.

## İlk örnek

Map için alışılmış ilk program kelime saymaktır:

```saqut title="count.sqt"
import { Map } from "map";

int main() {
    let text : string = "red blue red green red blue";
    let counts : Map<string, int> = new Map<string, int>();
    for (const word : string in text.words()) {
        counts.set(word, counts.getOr(word, 0) + 1);
    }
    for (const name : string, count : int in counts) {
        print(name + ": " + count.toString());
    }
    return 0;
}
```

```text output
red: 3
blue: 2
green: 1
```

## Satır satır

- `import { Map } from "map";` tipi getirir.
- `Map<string, int>` anahtarı `string`, değeri `int` olan sözlüktür. `new Map<string, int>()` boş bir tane yapar.
- `getOr(word, 0)` `word` için saklanan sayıdır; kelime henüz yoksa `0`.
- `set(word, ...)` yeni sayıyı saklar.
- `for (const name : string, count : int in counts)` her anahtarı değeriyle birlikte, anahtarların ilk eklenme sırasıyla gezer. İki tip de yazılır.

## Map üyeleri

Başvuruda: [`Map`](/tr/map/#map), [`Map.set`](/tr/map/#mapset), [`Map.get`](/tr/map/#mapget), [`Map.getOr`](/tr/map/#mapgetor), [`Map.has`](/tr/map/#maphas), [`Map.remove`](/tr/map/#mapremove), [`Map.length`](/tr/map/#maplength), [`Map.clear`](/tr/map/#mapclear), [`Map.keys`](/tr/map/#mapkeys), [`Map.values`](/tr/map/#mapvalues), [`Map.entries`](/tr/map/#mapentries), [`Map.forEach`](/tr/map/#mapforeach), [`Map.iterator`](/tr/map/#mapiterator), [`MapIterator`](/tr/map/#mapiterator-class), [`Entry`](/tr/map/#entry), [`mapOf`](/tr/map/#mapof).

Kendi sınıfınıza `for..in` döngüsünün istediği geziciyi yazmak [class](/tr/classes/) sayfasındadır.

```saqut title="lookup.sqt"
import { Map } from "map";

int main() {
    let ages : Map<string, int> = new Map<string, int>();
    ages.set("Ada", 36);
    ages.set("Alan", 41);
    ages.set("Ada", 37);

    print(ages.length());
    print(ages.has("Ada"));
    print(ages.get("Ada"));
    print(ages.get("Grace"));
    print(ages.getOr("Grace", 0));
    print(ages.remove("Alan"));
    print(ages.remove("Alan"));
    print(ages.length());
    ages.clear();
    print(ages.length());
    return 0;
}
```

```text output
2
true
37
null
0
true
false
1
0
```

## Map'ten dizi almak

`keys()`, `values()` ve `entries()` yeni diziler yapar. Sonradan map'i değiştirmek onları değiştirmez. Bu yüzden hepsine bakarken anahtar silmenin yolu budur:

```saqut title="arrays.sqt"
import { Map, Entry } from "map";

int main() {
    let stock : Map<string, int> = new Map<string, int>();
    stock.set("apple", 5);
    stock.set("pear", 0);
    stock.set("fig", 12);

    print(stock.keys());
    print(stock.values());
    for (const item : Entry<string, int> in stock.entries()) {
        print(item.key + " = " + item.value.toString());
    }

    for (const name : string in stock.keys()) {
        if (stock.getOr(name, 0) == 0) {
            stock.remove(name);
        }
    }
    print(stock.keys());

    stock.forEach(void(name : string, count : int) {
        stock.set(name, count * 2);
    });
    print(stock.values());
    return 0;
}
```

```text output
["apple", "pear", "fig"]
[5, 0, 12]
apple = 5
pear = 0
fig = 12
["apple", "fig"]
[10, 24]
```

`forEach` içinde, son döngüdeki gibi, bir anahtarın değerini değiştirebilirsiniz. Anahtar ekleyemez, silemezsiniz.

Değere göre sıralamak için `entries()` dizisini sıralayın. Map'in kendisi ekleme sırasını korur:

```saqut title="sorted.sqt"
import { Map, Entry } from "map";

int main() {
    let counts : Map<string, int> = new Map<string, int>();
    for (const word : string in "b a c a c a".words()) {
        counts.set(word, counts.getOr(word, 0) + 1);
    }
    let entries : Entry<string, int>[] = counts.entries();
    entries.sortBy(int(entry : Entry<string, int>) { return -entry.value; });
    for (const entry : Entry<string, int> in entries) {
        print(entry.value.toString() + "  " + entry.key);
    }
    return 0;
}
```

```text output
3  a
2  c
1  b
```

## Set

`Set<T>` her değeri bir kez tutar ve eklenme sırasını korur.

Başvuruda: [`Set`](/tr/map/#set-class), [`Set.add`](/tr/map/#setadd), [`Set.has`](/tr/map/#sethas), [`Set.remove`](/tr/map/#setremove), [`Set.length`](/tr/map/#setlength), [`Set.clear`](/tr/map/#setclear), [`Set.items`](/tr/map/#setitems), [`Set.union`](/tr/map/#setunion), [`Set.intersect`](/tr/map/#setintersect), [`Set.subtract`](/tr/map/#setsubtract), [`Set.iterator`](/tr/map/#setiterator), [`SetIterator`](/tr/map/#setiterator-class), [`setOf`](/tr/map/#setof).

Üç küme işlemi yeni bir küme yapar, iki girdi olduğu gibi kalır.

```saqut title="set.sqt"
import { Set, setOf } from "set";

int main() {
    let seen : Set<int> = new Set<int>();
    print(seen.add(3));
    print(seen.add(1));
    print(seen.add(3));
    print(seen.has(1));
    print(seen.length());
    print(seen.items());
    print(seen.remove(1));
    for (const n : int in seen) {
        print(n);
    }
    seen.clear();
    print(seen.length());

    let a : Set<string> = setOf(["ali", "bora", "cem"]);
    let b : Set<string> = setOf(["bora", "deniz"]);
    print(a.union(b).items());
    print(a.intersect(b).items());
    print(a.subtract(b).items());
    return 0;
}
```

```text output
true
true
false
true
2
[3, 1]
true
3
0
["ali", "bora", "cem", "deniz"]
["bora"]
["ali", "cem"]
```

## Hangi tipler anahtar olabilir

Anahtar ya da küme elemanı bir tam sayı, `byte`, `bool`, `string` ya da [enum](/tr/enums/) değeridir. Bu tiplere *hashable* denir: map, onları hızlı bulmak için onlardan bir sayı hesaplayabilir. Struct anahtar olamaz.

```saqut title="enumkey.sqt"
import { Map } from "map";

enum Color { Red, Green }

int main() {
    let paint : Map<Color, int> = new Map<Color, int>();
    paint.set(Color.Green, 2);
    paint.set(Color.Red, 7);
    for (const color : Color, liters : int in paint) {
        print(color.toString() + " " + liters.toString());
    }
    return 0;
}
```

```text output
Green 2
Red 7
```

```saqut title="structkey.sqt"
import { Map } from "map";

struct Point {
    x : int;
    y : int;
}

int main() {
    let names : Map<Point, string> = new Map<Point, string>();
    return 0;
}
```

```text error
structkey.sqt:9:21: error: Point is not Hashable (needed by `K` of `Map`): only integers, `byte`, `bool`, `string` and enum values can be keys [TypeMismatch]
structkey.sqt:9:46: error: Point is not Hashable (needed by `K` of `Map`): only integers, `byte`, `bool`, `string` and enum values can be keys [TypeMismatch]
```

İki sayıyı anahtar yapmak için onları bir metinde birleştirin, örneğin `"3,4"`.

## Thread'e göndermek

`Map` ya da `Set` başka bir [thread](/tr/threads/)'e verilemez. Bunun yerine içeriğini dizi olarak gönderin, karşı tarafta `mapOf` ya da `setOf` ile yenisini kurun:

```saqut title="send.sqt"
import { Map, Entry, mapOf } from "map";
import { Set, setOf } from "set";

void report(entries : channel<Entry<string, int>[]>, tags : channel<string[]>,
            done : channel<int>) {
    let stock : Map<string, int> = mapOf(entries.receive() ?? []);
    let wanted : Set<string> = setOf(tags.receive() ?? []);
    for (const name : string, count : int in stock) {
        if (wanted.has(name)) {
            print(name + ": " + count.toString());
        }
    }
    done.send(0);
}

int main() {
    let stock : Map<string, int> = new Map<string, int>();
    stock.set("apple", 5);
    stock.set("fig", 12);
    let wanted : Set<string> = setOf(["fig"]);

    let entries : channel<Entry<string, int>[]> = channel<Entry<string, int>[]>(1);
    let tags : channel<string[]> = channel<string[]>(1);
    let done : channel<int> = channel<int>(1);
    spawn report(entries, tags, done);
    entries.send(stock.entries());
    tags.send(wanted.items());
    done.receive();
    return 0;
}
```

```text output
fig: 12
```

Map'in kendisini vermek reddedilir:

```saqut title="sendmap.sqt"
import { Map } from "map";

void count(stock : Map<string, int>) {
    print(stock.length());
}

int main() {
    let stock : Map<string, int> = new Map<string, int>();
    spawn count(stock);
    return 0;
}
```

```text error
sendmap.sqt:9:17: error: class `Map<string, int>` cannot be a spawn argument [NotSendable]
  hint: send its contents: `entries()`
```

## Sık yapılan yanlış

`for..in` map'i gezerken anahtar eklemek ya da silmek programı durdurur. Aynı kural `forEach` ve set için de geçerlidir:

```saqut title="changed.sqt"
import { Map } from "map";

int main() {
    let stock : Map<string, int> = new Map<string, int>();
    stock.set("apple", 5);
    for (const name : string, count : int in stock) {
        stock.set(name + " juice", count);
    }
    return 0;
}
```

```text panic
panic: map or set changed during for-each at changed.sqt:6:5
```

Çözüm, yukarıdaki gibi `keys()` (set için `items()`) dizisini gezmektir.

## Alıştırma

`[3, 1, 3, 2, 1]` dizisindeki sayıları tekrarsız, ilk görünme sırasıyla yazdırın.

<details>
<summary>Cevap</summary>

```saqut title="ans.sqt"
import { setOf } from "set";

int main() {
    let numbers : int[] = [3, 1, 3, 2, 1];
    print(setOf(numbers).items());
    return 0;
}
```

```text output
[3, 1, 2]
```

</details>

Sırada: [for..in](/tr/for-in/).
