---
title: "memory"
description: "Döngü toplayıcıyı çalıştırın ve inceleyin."
tableOfContents:
  maxHeadingLevel: 4
---

[Döngü toplayıcıya](/tr/memory/#döngüler) ait fonksiyonlar. Programların çoğunun bunlara ihtiyacı olmaz.

## Başvuru

Her ad `"memory"`'den import ister. Hiçbiri hata döndürmez.

### collectCycles

```saqut signature
long collectCycles()
```

Erişilemeyen bütün döngüleri hemen boşaltır.

**Dönüş**: Boşaltılan nesne ve dizi sayısı; metinler sayılmaz.

### setCycleMode

```saqut signature
void setCycleMode(mode : int)
```

Toplayıcının ne zaman çalışacağını seçer.

**Parametreler**

- **mode** (`int`): 0 otomatik (varsayılan), 1 yalnız istenince, 2 hiç (döngüler sızar)

### CycleStats struct

```saqut signature
struct CycleStats {
    candidates : long;
    collected : long;
    runs : long;
}
```

Toplayıcının şimdiye kadar yaptıkları.

**Alanlar**

- **candidates** (`long`): kaydedilen aday
- **collected** (`long`): toplanan nesne
- **runs** (`long`): çalışma sayısı

### cycleStats

```saqut signature
CycleStats cycleStats()
```

Bu sayıları verir.

## İlk örnek

```saqut title="first.sqt"
import { collectCycles, setCycleMode, cycleStats, CycleStats } from "memory";

class Node {
    public next : opt<Node> = null;
}

void makeSelf() {
    let n = new Node();
    n.next = n;
}

int main() {
    setCycleMode(1);
    makeSelf();
    print(collectCycles().toString());
    let s : CycleStats = cycleStats();
    print(s.collected.toString());
    print(s.runs.toString());
    return 0;
}
```

```text output
1
1
1
```

Hiçbiri hata döndürmez.
