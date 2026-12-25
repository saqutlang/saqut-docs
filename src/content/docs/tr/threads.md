---
title: "Thread Nedir"
description: "Thread, programın içindeki tek bir iş akışıdır; bir programda birden çok olabilir."
---

Mutfakta çamaşır makinesini çalıştırıp yemek yapmaya geçersiniz. Makinenin başında beklemezsiniz: aynı zaman diliminde iki iş yürür. **Thread** programın içindeki böyle bir iştir; kendi başına ilerleyen bir komut dizisidir.

Her programda bir thread vardır: `main`'i çalıştıran. `spawn` yenisini başlatır:

```saqut title="first.sqt"
import { sleep } from "thread";

void washing() {
    sleep(50);
    print("washing machine: done");
}

int main() {
    spawn washing();
    print("I start cooking");
    return 0;
}
```

```text output
I start cooking
washing machine: done
```

## Satır satır

- `import`, bir thread'i bekleten `sleep` fonksiyonunu alır; burada makinenin ihtiyaç duyduğu süreyi temsil eder.
- `spawn washing();`, `washing` fonksiyonunu yeni bir thread olarak başlatır ve hemen devam eder.
- `main` `spawn` satırında beklemez, sonraki komuta geçer.
- `main` döndüğünde program diğer thread'lerin bitmesini yine de bekler.

Burada çamaşır 50 milisaniye sürdüğü için onun satırı sonda çıkar. Genel olarak thread'lerin çalışma sırası **garanti değildir**; sıra önemliyse biri diğerini bir [kanal](/tr/channels/) üzerinden beklemelidir.

saQut thread'leri **green thread**'dir: onları programın kendisi yönetir, bu yüzden başlatmaları işletim sistemi thread'i başlatmaktan çok daha hafiftir. `async` ya da `await` yoktur: bekleyen thread olduğu yerde durur, diğerleri çalışır.

Thread desteği beta aşamasındadır.

## Sayfaların sırası

1. [spawn](/tr/spawn/): thread başlatmak
2. [Kanallar](/tr/channels/): thread'ler arasında değer taşımak
3. [onMessage](/tr/on-message/): değer geldikçe tepki vermek
4. [Değer göndermek](/tr/sending-values/): değerin sahibi kim
5. [Kilitler ve atomikler](/tr/locks/): birden çok thread'in değiştirdiği veri
6. [Sık yapılan thread yanlışları](/tr/thread-mistakes/)
7. [Ne olunca ne durur](/tr/what-stops-when/): panic neyi bitirir, neyi kapatır
