---
title: "Bellek"
description: "saQut belleği referans sayarak geri verir; döngüleri bir toplayıcı temizler; weak nesneyi yaşatmaz."
---

Kurduğunuz her değer bellekte yer kaplar. saQut'ta bu yeri siz geri vermezsiniz: değeri artık hiçbir şey kullanmadığında serbest bırakılır.

```saqut title="first.sqt"
struct Page {
    text : string;
}

void work() {
    let page : Page = {text = "draft"};
    print(page.text);
}

int main() {
    work();
    return 0;
}
```

```text output
draft
```

`page`, `work` içinde kurulur. `work` bitince onu gösteren bir şey kalmaz ve belleği geri verilir.

## Referans sayımı

Her nesne, kendisini gösteren **referansların** (adlar, alanlar, dizi elemanları) sayısını tutar. Sayı 0 olunca nesne hemen serbest bırakılır. Bütün belleği taramak için programı durduran bir çöp toplayıcı yoktur.

## Döngüler

Birbirini gösteren iki nesnenin sayısı, başka kimse kullanmasa da 0'a inmez. Böyle bir halkaya **döngü** denir. saQut'un **döngü toplayıcısı** bunları kendisi bulup temizler. Sizin bir şey yapmanız gerekmez.

`memory` modülü toplayıcıyı elle çalıştırmanızı (`collectCycles`), ne yaptığını okumanızı (`cycleStats`) ya da kipini değiştirmenizi sağlar (`setCycleMode`: 0 otomatik, 1 elle, 2 kapalı; 2'de döngüler sızar).

```saqut title="cycle.sqt"
import { collectCycles, cycleStats, CycleStats } from "memory";

class Node {
    public next : opt<Node> = null;
}

void makeRing() {
    let a : Node = new Node();
    let b : Node = new Node();
    a.next = b;
    b.next = a;
}

int main() {
    makeRing();
    print(collectCycles().toString());
    let stats : CycleStats = cycleStats();
    print(stats.collected.toString());
    return 0;
}
```

```text output
2
2
```

## weak

`weak<T>` referansı bir sınıf nesnesini gösterir ama onu yaşatmaz. `get()` nesneyi, nesne gitmişse `null` verir. Çocuktan ebeveyne olduğu gibi geri bağlantılarda işe yarar. Zorunlu değildir: onsuz da döngüler toplanır.

```saqut title="weak.sqt"
class Item {
    public name : string;

    Item(name : string) {
        this.name = name;
    }
}

int main() {
    let strong : opt<Item> = new Item("book");
    let link : weak<Item> = weak(strong ?? new Item("none"));

    let first : opt<Item> = link.get();
    if (first != null) {
        print("still here");
    }

    first = null;
    strong = null;
    if (link.get() == null) {
        print("gone");
    }
    return 0;
}
```

```text output
still here
gone
```

## Sık yapılan yanlış

`weak` yalnız sınıf nesneleriyle çalışır:

```saqut title="weakarr.sqt"
int main() {
    let numbers : int[] = [1];
    let w : weak<int[]> = weak(numbers);
    return 0;
}
```

```text error
weakarr.sqt:3:13: error: `weak<T>` needs a class type, found int[] [TypeMismatch]
hint: numbers, strings, arrays, structs and interfaces cannot be weak targets
weakarr.sqt:3:32: error: `weak(x)` needs a class object, found int[] [TypeMismatch]
hint: only class objects can be weak targets
```
