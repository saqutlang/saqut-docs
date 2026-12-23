---
title: "os"
description: "Bilgisayar ve belleği hakkında bilgi."
upcoming: true
---

`os` modülü programın çalıştığı makineyi anlatır.

- `string osName()`<br />işletim sisteminin adı
- `string osArch()`<br />işlemci mimarisi
- `string osHostname()`<br />bilgisayarın adı
- `opt<string> osUser()`<br />kullanıcı adı ya da null
- `long memoryTotal()`<br />makinenin belleği, bayt
- `long memoryAvailable()`<br />kullanılabilir bellek, bayt
- `long processMemory()`<br />bu programın kullandığı bellek, bayt

Hiçbiri `Result` döndürmez; `osUser` ad yoksa `null` verir.

```saqut title="use.sqt"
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
