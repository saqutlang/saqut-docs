---
title: "utf8 ve latin1"
description: "Metni bayta, baytı metne çevirin."
---

Dosyalar ve akışlar bayt taşır. **Kodlama**, hangi baytların hangi harfe karşılık geldiğini söyler. İki modülde de aynı iki fonksiyon vardır:

- `byte[] encode(text : string)`<br />metinden bayta
- `Result<string> decode(data : byte[])`<br />bayttan metne; baytlar geçerli değilse hata

Arkanızdan bir çeviri yapılmaz: kodlamayı siz seçer, siz çağırırsınız.

```saqut title="use.sqt"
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

```text output
4
kuş
abc
```

`text as byte[]` ve `bytes as string` dönüşümleri bugün de vardır. `bytes as string` hiçbir şeyi denetlemez; `utf8` `decode` geçersiz girdiyi bildirir.

## Baytlar hatalıysa

`utf8` `decode` sorunun nerede başladığını söyler (baytlar 0'dan sayılır). Latin-1'de yalnız 256 harf vardır: onda olmayan bir harfte `encode` programı panic ile durdurur.

```saqut title="bad.sqt"
import { decode } from "utf8";

int main() {
    let text : string = decode([104 as byte, 255 as byte]) catch e {
        print(e.message);
        yield "";
    };
    return 0;
}
```

```text output
invalid UTF-8 at byte 1
```

```saqut title="panic.sqt"
import { encode } from "latin1";

int main() {
    let data : byte[] = encode("kuş");
    return 0;
}
```

```text panic
panic: character does not fit in Latin-1
```
