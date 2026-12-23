---
title: "thread"
description: "Green thread'lerin beklemesini ve çalışmasını yönetin."
---

[Thread'leri](/tr/threads/) yöneten fonksiyonlar.

```saqut title="first.sqt"
import { sleep, yieldNow, cpuCount, setMaxRunning, maxRunning, setPreemption } from "thread";

void slow() {
    sleep(20);
    print("slow thread");
}

int main() {
    print((cpuCount() >= 1).toString());
    setMaxRunning(1);
    print(maxRunning());
    setPreemption(true);
    spawn slow();
    yieldNow();
    print("main");
    return 0;
}
```

```text output
true
1
main
slow thread
```

| İmza | Ne yapar |
|---|---|
| `void sleep(milliseconds : int)` | çağıran thread en az bu kadar bekler |
| `void yieldNow()` | hazır olan diğer thread'ler bir kez çalışır |
| `int cpuCount()` | işlemci sayısı |
| `void setMaxRunning(count : int)` | aynı anda en çok bu kadar işletim sistemi thread'i çalışır; en az 1 |
| `int maxRunning()` | bu sınır |
| `void setPreemption(on : bool)` | `true` (varsayılan): başkası hazırken 10 ms'den uzun çalışan thread kesilir; `false`: işlemciyi yalnız kendisi bırakır |

Hiçbiri hata döndürmez.
