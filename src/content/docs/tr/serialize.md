---
title: "serialize"
description: "Değerleri bayta çevirip geri alma; önbellek ve geçici saklama için."
tableOfContents:
  maxHeadingLevel: 4
---

Bir değeri **serileştirmek** (serialize), onu dosyada saklanabilecek baytlara çevirmektir. **Geri çözmek** (deserialize), o baytlardan değeri yeniden okumaktır.

## Başvuru

İki ad da `"serialize"`'den import ister. Tip `Serializable` olmalıdır: bkz. [Neler serileştirilebilir](/tr/serialize/#neler-serileştirilebilir).

**Hata tipleri**: her giriş [hatasının](/tr/errors/) `type` değerini söyler.

### serialize

```saqut signature
byte[] serialize<T : Serializable>(
    value : T
)
```

Değeri sıkışık baytlara çevirir. İki kez ulaşılan struct ya da dizi bir kez yazılır; döngüler korunur.

**Parametreler**

- **value** (`T`): değer

### deserialize

```saqut signature
Result<T> deserialize<T : Serializable>(
    data : byte[]
)
```

Değeri geri okur. Tipi siz yazarsınız: `deserialize<City>(data)`.

**Parametreler**

- **data** (`byte[]`): [`serialize`](/tr/serialize/#serialize)'ın verdiği baytlar

**Hatalar**: Baytlar bozuktur ya da başka tipten yazılmıştır.

**Hata tipi**: `InvalidData`.

## İlk örnek

```saqut title="first.sqt"
import { serialize, deserialize } from "serialize";

struct City {
    name : string;
    people : int;
    twin : opt<string>;
}

Result<void> work() {
    let city : City = {name = "London", people = 8800000, twin = "Berlin"};
    let data : byte[] = serialize(city);
    let back : City = deserialize<City>(data)?;
    print(back.name);
    print(back.people);
    print(back.twin ?? "none");
    return;
}

int main() {
    work() catch e {
        print(e.message);
    };
    return 0;
}
```

```text output
London
8800000
Berlin
```

`deserialize` tipi baytlardan tahmin edemez, bu yüzden `<` ile `>` arasına yazarsınız: `deserialize<City>(data)`. Bkz. [generics](/tr/generics/).

## Neler serileştirilebilir

Tip için kural `Serializable`'dır: sayılar (`byte` ve `decimal` dahil), `bool`, `string`, enum'lar, struct'lar ve bunların dizileri ile [opsiyonelleri](/tr/optional/). Sınıf, işlev, kanal, kilit, atomik ya da tanıtıcı (handle) derleme sırasında reddedilir:

```saqut title="class.sqt"
import { serialize } from "serialize";

class Box {
    public value : int;

    Box(value : int) {
        this.value = value;
    }
}

int main() {
    let data : byte[] = serialize(new Box(1));
    return 0;
}
```

```text error
class.sqt:12:25: error: `Box` cannot be serialized: Box is a class (needed by `T` of `serialize`) [TypeMismatch]
  hint: only numbers, bool, string, decimal, enums, structs, arrays and opts of them can be
```

İki kez ulaşılan bir struct ya da dizi bir kez yazılır; kendine geri dönen bir yapı da öyle kalır:

```saqut title="kinds.sqt"
import { serialize, deserialize } from "serialize";

enum Color { Red, Green }

struct Node {
    name : string;
    next : opt<Node>;
}

Result<void> work() {
    let price : decimal = 19.90;
    print(deserialize<decimal>(serialize(price))?.toString());
    print(deserialize<Color>(serialize(Color.Green))? as int);
    let numbers : int[][] = [[1, 2], [3]];
    print(deserialize<int[][]>(serialize(numbers))?.length);

    let first : Node = {name = "a", next = null};
    let second : Node = {name = "b", next = first};
    first.next = second;
    let twin : Node = deserialize<Node>(serialize(first))?;
    let after : Node = twin.next else {
        return;
    };
    print(after.name);
    let around : Node = after.next else {
        return;
    };
    print(around.name);
    return;
}

int main() {
    work() catch e {
        print(e.message);
    };
    return 0;
}
```

```text output
19.9
1
2
b
a
```

## Önbellek dosyası

**Önbellek**, bir şeyi yeniden hesaplamamak için saklanan kopyadır.

```saqut title="cache.sqt"
import { serialize, deserialize } from "serialize";
import { readFile, writeFile } from "fs";

struct City {
    name : string;
    people : int;
}

Result<void> save(path : string, cities : City[]) {
    writeFile(path, serialize<City[]>(cities))?;
    return;
}

Result<City[]> load(path : string) {
    let data : byte[] = readFile(path)?;
    return deserialize<City[]>(data)?;
}

Result<void> work() {
    let cities : City[] = [{name = "London", people = 8800000}, {name = "Wilmslow", people = 26000}];
    save("cities.cache", cities)?;
    for (const city : City in load("cities.cache")?) {
        print(city.name + ": " + city.people.toString());
    }
    return;
}

int main() {
    work() catch e {
        print(e.message);
    };
    return 0;
}
```

```text output
London: 8800000
Wilmslow: 26000
```

Depodaki `examples/cache.sqt` bunun daha uzun bir halidir.

## Baytlar yanlışsa

Bozuk baytlar ve başka bir tipten yazılmış baytlar hata verir; programı hiç durdurmaz.

```saqut title="wrong.sqt"
import { serialize, deserialize } from "serialize";

struct City {
    name : string;
}

int main() {
    let data : byte[] = serialize("just a text");
    let city : City = deserialize<City>(data) catch e {
        print(e.message);
        yield {name = "unknown"};
    };
    print(city.name);

    let broken : byte[] = serialize<City>({name = "London"});
    broken.pop();
    deserialize<City>(broken) catch e {
        print(e.message);
        yield {name = "unknown"};
    };
    return 0;
}
```

```text output
deserialize: the data was written from another type
unknown
deserialize: a length is larger than the rest of the data at byte 2
```

Programın sürümleri arasında uyum sözü yoktur. Bir struct'ı değiştirirseniz eski dosyalar reddedilir; onları yeniden üretin. Uzun süre saklanacak ya da başka programların okuyacağı veri için [JSON](/tr/json/) gibi bir metin biçimi kullanın.

## Alıştırma

Bir diziyi serileştirin, geri okuyun, kopyayı değiştirin ve aslının aynı kaldığını görün.

<details>
<summary>Cevap</summary>

```saqut title="ans.sqt"
import { serialize, deserialize } from "serialize";

int main() {
    let scores : int[] = [3, 9, 4];
    let data : byte[] = serialize(scores);
    let twin : int[] = deserialize<int[]>(data) ?? [];
    twin[0] = 100;
    print(scores[0]);
    print(twin[0]);
    return 0;
}
```

```text output
3
100
```

</details>
