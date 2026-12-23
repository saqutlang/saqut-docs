---
title: "utf8 ve latin1"
description: "Metni bayta, baytı metne çevirin."
upcoming: true
---

Dosyalar ve akışlar bayt taşır. **Kodlama**, hangi baytların hangi harfe karşılık geldiğini söyler. İki modülde de aynı iki fonksiyon vardır:

```text
byte[]         encode(text : string)    // metinden bayta
Result<string> decode(data : byte[])    // bayttan metne; baytlar geçerli değilse hata
```

Arkanızdan bir çeviri yapılmaz: kodlamayı siz seçer, siz çağırırsınız.

```c title="use.sqt"
import { encode, decode } from "utf8";
import { encode as toLatin1, decode as fromLatin1 } from "latin1";

int main() {
    let bytes : byte[] = encode("kuş");
    print(bytes.length);
    print(decode(bytes) ?? "invalid");

    let other : byte[] = toLatin1("abc");
    print(fromLatin1(other) ?? "invalid");
    return 0;
}
```

`text as byte[]` ve `bytes as string` dönüşümleri bugün de vardır. `bytes as string` hiçbir şeyi denetlemez; `utf8` `decode` geçersiz girdiyi bildirir.
