---
title: "memory"
description: "Döngü toplayıcıyı çalıştırın ve inceleyin."
---

[Döngü toplayıcıya](/tr/memory/#döngüler) ait fonksiyonlar. Programların çoğunun bunlara ihtiyacı olmaz.

```saqut title="first.sqt"
import { collectCycles, setCycleMode, cycleStats, CycleStats } from "memory";

class Node {
    public next : opt<Node> = null;
}

void makeSelf() {
    let n : Node = new Node();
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

| İmza | Ne yapar |
|---|---|
| `long collectCycles()` | ulaşılamayan bütün döngüleri hemen temizler; serbest bırakılan nesne ve dizi sayısını döndürür |
| `void setCycleMode(mode : int)` | 0 otomatik (varsayılan), 1 yalnız istenince, 2 hiç (döngüler sızar) |
| `CycleStats cycleStats()` | `candidates`, `collected` ve `runs`, hepsi `long` |

Hiçbiri hata döndürmez.
