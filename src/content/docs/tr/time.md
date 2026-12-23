---
title: "time"
description: "Saat ve süre ölçme."
---

`time` modülünde iki saat vardır.

- `long nowMillis()`<br />duvar saati, milisaniye
- `long monotonicNanos()`<br />süre ölçmek için saat, nanosaniye

**Duvar saati** saatin kaç olduğunu söyler ve değiştirilebilir, örneğin bilgisayarın saati düzeltildiğinde. **Tekdüze** (monotonic) saat hiç geri gitmez; bir işin ne kadar sürdüğünü ölçmek için onu iki kez okuyup farkını alın. Henüz bir tarih tipi yoktur.

```saqut title="use.sqt"
import { nowMillis, monotonicNanos } from "time";

int main() {
    let start : long = monotonicNanos();
    let total : long = 0;
    for (let i : int = 0; i < 1000; i += 1) {
        total += i as long;
    }
    let elapsed : long = monotonicNanos() - start;
    print(total.toString());
    print((elapsed >= 0).toString());

    let now : long = nowMillis();
    print((now > 1700000000000).toString());
    return 0;
}
```

```text output
499500
true
true
```

Sürelerin kendisi her çalıştırmada farklıdır. Döngünün kaç nanosaniye sürdüğünü `print(elapsed.toString());` gösterir. `nowMillis` 1970 yılının başından (UTC) sayar.
