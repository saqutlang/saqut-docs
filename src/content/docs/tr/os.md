---
title: "os"
description: "Bilgisayar ve belleği hakkında bilgi."
upcoming: true
---

`os` modülü programın çalıştığı makineyi anlatır.

```text
string      osName()            // işletim sisteminin adı
string      osArch()            // işlemci mimarisi
string      osHostname()        // bilgisayarın adı
opt<string> osUser()            // kullanıcı adı ya da null
long        memoryTotal()       // makinenin belleği, bayt
long        memoryAvailable()   // kullanılabilir bellek, bayt
long        processMemory()     // bu programın kullandığı bellek, bayt
```

Hiçbiri `Result` döndürmez; `osUser` ad yoksa `null` verir.

```c title="use.sqt"
import { osName, osArch, osHostname, osUser, memoryTotal, memoryAvailable, processMemory } from "os";

int main() {
    print(osName());
    print(osArch());
    print(osHostname());
    print(osUser() ?? "unknown");
    print(memoryTotal().toString());
    print(memoryAvailable().toString());
    print(processMemory().toString());
    return 0;
}
```
