---
title: "os"
description: "Bilgisayar ve belleği hakkında bilgi."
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
import { osName, osArch, memoryTotal, memoryAvailable, processMemory } from "os";

int main() {
    print(osName());
    print(osArch());
    print((memoryAvailable() <= memoryTotal()).toString());
    print((processMemory() > 0).toString());
    return 0;
}
```

```text output
linux
x86_64
true
true
```

Bellek miktarları makineden makineye ve çalıştırmadan çalıştırmaya değişir; bu yüzden örnek onları yalnız karşılaştırır. Bayt sayısını `print(memoryTotal().toString());` gösterir. `osHostname()` ve `osUser() ?? "unknown"` bilgisayarınızdaki adları verir.
