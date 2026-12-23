---
title: "time"
description: "Saat ve süre ölçme."
upcoming: true
---

`time` modülünde iki saat vardır.

```text
long nowMillis()         // duvar saati, milisaniye
long monotonicNanos()    // süre ölçmek için saat, nanosaniye
```

**Duvar saati** saatin kaç olduğunu söyler ve değiştirilebilir, örneğin bilgisayarın saati düzeltildiğinde. **Tekdüze** (monotonic) saat hiç geri gitmez; bir işin ne kadar sürdüğünü ölçmek için onu iki kez okuyup farkını alın. Henüz bir tarih tipi yoktur.

```c title="use.sqt"
import { nowMillis, monotonicNanos } from "time";

int main() {
    let start : long = monotonicNanos();
    let total : long = 0;
    for (let i : int = 0; i < 1000; i += 1) {
        total += i as long;
    }
    let elapsed : long = monotonicNanos() - start;
    print(elapsed.toString());
    print(nowMillis().toString());
    return 0;
}
```
