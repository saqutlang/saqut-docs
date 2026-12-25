---
title: "os"
description: "Bilgisayar ve belleği hakkında bilgi."
tableOfContents:
  maxHeadingLevel: 4
---

`os` modülü programın çalıştığı makineyi anlatır.

Hiçbiri `Result` döndürmez; `osUser` ad yoksa `null` verir.

## Başvuru

Her ad `"os"`'tan import ister. Hiçbiri `Result` döndürmez.

### osName

```saqut signature
string osName()
```

İşletim sisteminin adı, `"linux"`.

### osArch

```saqut signature
string osArch()
```

Çekirdeğin verdiği makine türü, örneğin `"x86_64"`.

### osHostname

```saqut signature
string osHostname()
```

Bilgisayarın adı.

### osUser

```saqut signature
opt<string> osUser()
```

Programı çalıştıran kullanıcının adı ya da `null`.

### memoryTotal

```saqut signature
long memoryTotal()
```

Makinenin belleği, bayt; bilinmiyorsa 0.

### memoryAvailable

```saqut signature
long memoryAvailable()
```

Yeni bir programın takas yapmadan kullanabileceği bellek, bayt.

### processMemory

```saqut signature
long processMemory()
```

Bu programın RAM'de tuttuğu bellek, bayt.

### homeDirectory

```saqut signature
opt<string> homeDirectory()
```

Kullanıcının ev dizini ya da `null`.

### tempDirectory

```saqut signature
string tempDirectory()
```

Geçici dosyaların yeri: `TMPDIR`, yoksa `/tmp`. Var olduğu denetlenmez.

### uptime

```saqut signature
long uptime()
```

Makine açıldığından beri milisaniye, uyku süresi dahil.

### osVersion

```saqut signature
string osVersion()
```

Dağıtımın adı, örneğin `"Arch Linux"`; bilinmiyorsa `"Linux"`.

### kernelVersion

```saqut signature
string kernelVersion()
```

Çalışan çekirdeğin sürümü.

### loadAverage

```saqut signature
double[] loadAverage()
```

Son 1, 5 ve 15 dakikada çalışan ya da bekleyen iş sayısının ortalaması; bilinmiyorsa boş.

### userId

```saqut signature
int userId()
```

Programı çalıştıran kullanıcının numarası.

### groupId

```saqut signature
int groupId()
```

O kullanıcının grup numarası.

### cpuModel

```saqut signature
opt<string> cpuModel()
```

İşlemcinin adı ya da `null`.

## İlk örnek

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
