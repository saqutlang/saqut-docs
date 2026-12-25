---
title: "map ve set"
description: "Map ile anahtardan değeri bulun, Set ile her değeri bir kez tutun."
---

**Map** (sözlük) değerleri anahtarların altında saklar. `"apple"` anahtarını verirsiniz, onun için saklanan sayıyı alırsınız. **Set** (küme) değerleri tekrarsız saklar. İkisi `map` ve `set` modüllerinden gelir.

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

- `void set(key : K, value : V)`<br />değeri saklar; zaten olan anahtar sıradaki yerini korur
- `opt<V> get(key : K)`<br />değer, anahtar yoksa `null` (bkz. [opt](/tr/optional/))
- `V getOr(key : K, fallback : V)`<br />değer, yoksa `fallback`
- `bool has(key : K)`<br />anahtar var mı
- `bool remove(key : K)`<br />anahtarı siler; yoksa `false`
- `int length()`<br />anahtar sayısı
- `void clear()`<br />hepsini siler
- `K[] keys()`, `V[] values()`<br />anahtarların ya da değerlerin yeni bir [dizisi](/tr/arrays/)
- `Entry<K, V>[] entries()`<br />çiftlerin yeni bir dizisi; `Entry`, `key` ve `value` alanları olan bir [struct](/tr/structs/)'tır
- `void forEach(action : void(K, V))`<br />her anahtar ve değerle bir fonksiyonu çağırır
- `MapIterator<K, V> iterator()`<br />`for..in`'in kullandığı şey; sizin çağırmanız gerekmez
- `Map<K, V> mapOf(entries : Entry<K, V>[])`<br />çiftlerden map kuran fonksiyon; tekrarlanan anahtar ilk yerini ve son değerini alır

`iterator()` gezicisinin `next()`, `key()`, `value()` ve `stale()` (anahtar eklenmiş ya da silinmişse true) metodları vardır. Modül onu `MapIterator` adıyla dışa açar. Kendi sınıfınıza böyle bir gezici yazmak [class](/tr/classes/) sayfasındadır.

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

- `bool add(value : T)`<br />ekler; zaten varsa `false`
- `bool has(value : T)`, `bool remove(value : T)`, `int length()`, `void clear()`
- `T[] items()`<br />değerlerin yeni bir dizisi
- `Set<T> union(other : Set<T>)`<br />iki kümenin herhangi birinde olanlar
- `Set<T> intersect(other : Set<T>)`<br />ikisinde de olanlar
- `Set<T> subtract(other : Set<T>)`<br />bu kümede olup ötekinde olmayanlar
- `SetIterator<T> iterator()`<br />`for..in`'in kullandığı şey; tipi `SetIterator`'dır, `next()`, `value()` ve `stale()` metodları vardır
- `Set<T> setOf(items : T[])`<br />diziden küme kuran fonksiyon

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
