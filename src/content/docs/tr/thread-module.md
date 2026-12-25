---
title: "thread"
description: "Green thread'lerin beklemesini ve çalışmasını yönetin."
tableOfContents:
  maxHeadingLevel: 4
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

Hiçbiri hata döndürmez.

## Başvuru

Bu fonksiyonlar `"thread"`'den import ister.

### sleep

```saqut signature
void sleep(milliseconds : int)
```

Çağıran thread'i en az bu kadar bekletir; bu sırada ötekiler çalışır.

**Parametreler**

- **milliseconds** (`int`): bekleme süresi

### yieldNow

```saqut signature
void yieldNow()
```

Hazır bekleyen öteki thread'lere bir kez sıra verir.

### cpuCount

```saqut signature
int cpuCount()
```

İşlemci sayısını verir.

### setMaxRunning

```saqut signature
void setMaxRunning(count : int)
```

Aynı anda en çok kaç işletim sistemi thread'inin çalışacağını ayarlar.

**Parametreler**

- **count** (`int`): sınır; 1'den küçük değerler 1 sayılır

### maxRunning

```saqut signature
int maxRunning()
```

Bu sınırı verir.

### setPreemption

```saqut signature
void setPreemption(on : bool)
```

`true` (varsayılan) iken, başka biri hazır beklerken 10 ms'den uzun çalışan thread kesilir. `false` iken işlemciyi yalnız kendisi bırakır: bekleyerek, [`sleep`](/tr/thread-module/#sleep) ya da [`yieldNow`](/tr/thread-module/#yieldnow) ile.

**Parametreler**

- **on** (`bool`): kesmeyi açar ya da kapatır

