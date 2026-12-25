---
title: "stdin, stdout ve stderr"
description: "Programın girdisini okuyun, çıktı ve hata akışlarına yazın."
---

Program metni **standart girdiden** alır ve **standart çıktıya** yazar. Hata iletileri sonuçlardan ayrılabilsin diye **standart hataya** gider.

## stdin

- `Result<opt<string>> readLine()`<br />satır sonu olmadan sonraki satır; girdi bittiyse null
- `Result<string> readAll()`<br />girdinin tamamı, metin olarak
- `Result<byte[]> readBytes()`<br />girdi, bayt olarak

```saqut title="lines.sqt"
import { readLine } from "stdin";

Result<int> count() {
    let total = 0;
    while (true) {
        const line : string = readLine()? else { break; };
        total += 1;
        print(total.toString() + ": " + line);
    }
    return total;
}

int main() {
    print(count() ?? -1);
    return 0;
}
```

```text input
apple
pear
```

```text output
1: apple
2: pear
2
```

"input" ile gösterilen blok programa verilen girdidir. Denemek için metni programa yönlendirin:

```bash
printf 'apple\npear\n' | saqut run lines.sqt
```

Satırları elle yazıp girdiyi Ctrl+D ile de bitirebilirsiniz.

`readAll` girdinin UTF-8 metin olup olmadığını **denetlemez**; geçersiz baytlar metnin içine girer. Bu önemliyse `readBytes` ile okuyup [`utf8`](/tr/encoding/) `decode` ile çevirin.

## stdout ve stderr

İki modülde de aynı iki fonksiyon vardır:

- `Result<void> write(text : string)`
- `Result<void> writeBytes(data : byte[])`

`print`'ten farklı olarak `write` tam verdiğiniz metni yazar; satırın bitmesi gereken yere `\n` koyun.

```saqut title="write.sqt"
import { write } from "stdout";
import { write as writeError } from "stderr";

Result<void> report() {
    write("result: ")?;
    write("42\n")?;
    writeError("warning: example\n")?;
    return;
}

int main() {
    report() catch e {
        print(e.message);
    };
    return 0;
}
```

```text output
result: 42
```

```text stderr
warning: example
```

Akış okunamaz ya da yazılamazsa bunların hepsi hata döndürür.
