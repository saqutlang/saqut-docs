---
title: "saqut Komutu"
description: "Tek bir program, saqut, kodunuzu çalıştırır, derler ve denetler."
upcoming: true
---

Her iş `saqut` programının bir komutudur. `run`, `lsp` ve `dap` bugün çalışıyor; diğer komutlar alpha.1 ile gelecek.

```sh
saqut run app.sqt
```

## Sıra

```text
saqut [komut] [dosya] [bayraklar]
```

Önce komut, sonra dosya yazılır; bayraklar her zaman en sondadır.

## Komutlar

| Komut | Ne yapar |
|---|---|
| `saqut run app.sqt` | derler ve çalıştırır |
| `saqut build app.sqt -o app.elf` | tek bir çalıştırılabilir (ELF) dosya üretir |
| `saqut check app.sqt` | yalnız hataları gösterir |
| `saqut bench app.sqt` | programın başarımını ölçer |
| `saqut ir app.sqt` | ara gösterimi yazdırır |
| `saqut exec "3 + 4 * 2"` | komut satırında verilen ifadeyi hesaplar |
| `saqut docs` | programın içindeki belgeler |
| `saqut lsp` | dil sunucusu; [editörler](/tr/editor-setup/) kullanır |
| `saqut dap` | hata ayıklayıcı bağdaştırıcısı; editörler kullanır |

`build` için `-o` zorunludur. Ad verilmezse dosya üretilmez, hata verilir.

## Programınıza argüman vermek

`--` işaretinden öncekiler `saqut`'un, sonrakiler programınızındır:

```sh
saqut run app.sqt --debug -- girdi.txt --hizli
```

Burada `--debug`'ı derleyici okur (taşma denetimlerini açar). `girdi.txt` ve `--hizli` programa gider. Yalnız ilk `--` alınır; sonrakiler programa olduğu gibi ulaşır.

Program bunları [`sys`](/tr/sys/) modülündeki `args` ile okur:

```saqut title="args.sqt"
import { args } from "sys";

int main() {
    for (const a : string in args()) {
        print(a);
    }
    return 0;
}
```
