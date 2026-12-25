---
title: "stdin, stdout ve stderr"
description: "Programın girdisini okuyun, çıktı ve hata akışlarına yazın."
tableOfContents:
  maxHeadingLevel: 4
---

Program metni **standart girdiden** alır ve **standart çıktıya** yazar. Hata iletileri sonuçlardan ayrılabilsin diye **standart hataya** gider.

## Başvuru

Adları `"stdin"`, `"stdout"` ya da `"stderr"`'den import edin. [`write`](/tr/standard-streams/#write) ve [`writeBytes`](/tr/standard-streams/#writebytes) iki çıktı modülünde de vardır. İkisini birden kullanmak için birini yeniden adlandırın: `import { write as writeError } from "stderr";`.

**Hata tipleri**: her giriş [hatasının](/tr/errors/) `type` değerini söyler. "Sistemin nedeni", tipin işletim sisteminin bildirdiği nedene göre seçildiği anlamına gelir (`NotFound`, `AlreadyExists`, `PermissionDenied`, `InvalidArgument`, `Closed`, `ConnectionFailed`, `TimedOut`, `LimitReached`, `Unsupported` ya da `Other`); `e.code` de o nedenin adını tutar, örneğin `"ENOENT"`.

### readLine

```saqut signature
Result<opt<string>> readLine()
```

Girdinin sıradaki satırını `\n` olmadan verir, girdi bittiyse `null`. `\n`'den önceki `\r` kalır.

**Hatalar**: Girdi okunamaz.

**Hata tipi**: Sistemin nedeni.

### readAll

```saqut signature
Result<string> readAll()
```

Girdinin kalanının tamamını metin olarak verir. Girdinin UTF-8 olduğunu denetlemez.

**Hatalar**: Girdi okunamaz.

**Hata tipi**: Sistemin nedeni.

### readBytes

```saqut signature
Result<byte[]> readBytes()
```

Girdinin kalanının tamamını bayt olarak verir.

**Hatalar**: Girdi okunamaz.

**Hata tipi**: Sistemin nedeni.

### read

```saqut signature
Result<byte[]> read(max : int)
```

Bayt gelir gelmez en az bir, en çok `max` bayt verir. Boş dizi girdinin bittiğini söyler.

**Parametreler**

- **max** (`int`): alınacak en çok bayt

**Hatalar**: `max` 1'den küçüktür ya da girdi okunamaz.

**Hata tipi**: `max` 1'den küçükse `InvalidArgument`; öteki durumlarda sistemin nedeni.

### write

```saqut signature
Result<void> write(text : string)
Result<void> write(text : string)
```

Metni olduğu gibi standart çıktıya (`"stdout"`) ya da standart hataya (`"stderr"`) yazar. Satır sonu eklemez.

**Parametreler**

- **text** (`string`): yazılacak metin

**Hatalar**: Akışa yazılamaz; örneğin kapanmış boru ya da dolu disk.

**Hata tipi**: Sistemin nedeni.

### writeBytes

```saqut signature
Result<void> writeBytes(data : byte[])
Result<void> writeBytes(data : byte[])
```

[`write`](/tr/standard-streams/#write) gibidir, baytlarla.

**Parametreler**

- **data** (`byte[]`): yazılacak baytlar

**Hatalar**: Akışa yazılamaz; örneğin kapanmış boru ya da dolu disk.

**Hata tipi**: Sistemin nedeni.

## stdin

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
