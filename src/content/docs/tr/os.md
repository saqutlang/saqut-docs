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

## Bilgisayar hakkında daha fazlası

- `opt<string> homeDirectory()`<br />kullanıcının ev dizini
- `string tempDirectory()`<br />geçici dosyaların gittiği yer (`TMPDIR` ya da `/tmp`)
- `long uptime()`<br />makine açıldığından beri geçen milisaniye
- `string osVersion()`, `string kernelVersion()`<br />dağıtımın adı ve çekirdeğin sürümü
- `double[] loadAverage()`<br />son 1, 5 ve 15 dakikada makinenin yoğunluğu; bilinmiyorsa boş
- `int userId()`, `int groupId()`<br />programı çalıştıran kullanıcının ve grubun numarası
- `opt<string> cpuModel()`<br />işlemcinin adı ya da `null`

```saqut title="more.sqt"
import { homeDirectory, tempDirectory, uptime, osVersion, kernelVersion, loadAverage, userId, groupId, cpuModel } from "os";

int main() {
    print((homeDirectory() != null).toString());
    print((tempDirectory() != "").toString());
    print((uptime() > 0).toString());
    print((osVersion() != "").toString());
    print((kernelVersion() != "").toString());
    print(loadAverage().length);
    print((userId() >= 0 && groupId() >= 0).toString());
    let cpu : string = cpuModel() ?? "unknown";
    print((cpu != "").toString());
    return 0;
}
```

```text output
true
true
true
true
true
3
true
true
```
