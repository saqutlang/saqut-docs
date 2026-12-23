---
title: "stdin, stdout ve stderr"
description: "Programın girdisini okuyun, çıktı ve hata akışlarına yazın."
upcoming: true
---

Program metni **standart girdiden** alır ve **standart çıktıya** yazar. Hata iletileri sonuçlardan ayrılabilsin diye **standart hataya** gider.

## stdin

- `Result<opt<string>> readLine()`<br />satır sonu olmadan sonraki satır; girdi bittiyse null
- `Result<string> readAll()`<br />girdinin tamamı, metin olarak
- `Result<byte[]> readBytes()`<br />girdi, bayt olarak

```saqut title="lines.sqt"
import { readLine } from "stdin";

Result<int> count() {
    let total : int = 0;
    while (true) {
        let line : opt<string> = readLine()?;
        if (line == null) {
            break;
        }
        total += 1;
    }
    return total;
}

int main() {
    print(count() ?? -1);
    return 0;
}
```

## stdout ve stderr

İki modülde de aynı iki fonksiyon vardır:

- `Result<void> write(text : string)`
- `Result<void> writeBytes(data : byte[])`

`print`'ten farklı olarak `write` tam verdiğiniz metni yazar; satırın bitmesi gereken yere `\n` koyun.

```saqut title="write.sqt"
import { write } from "stdout";
import { write as writeError } from "stderr";

Result<int> report() {
    write("result: ")?;
    write("42\n")?;
    writeError("warning: example\n")?;
    return 0;
}

int main() {
    return report() ?? 1;
}
```

Akış okunamaz ya da yazılamazsa bunların hepsi hata döndürür.
