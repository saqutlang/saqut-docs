---
title: "saqut Komutu"
description: "Tek bir program, saqut, kodunuzu çalıştırır, denetler, derler ve ölçer."
---

Her iş tek bir programın, `saqut`'un komutudur. En çok `run` komutunu kullanırsınız:

```sh
saqut run app.sqt
```

`saqut app.sqt` aynı işin kısa yazımıdır.

## Sıra

```text
saqut [komut] [dosya] [bayraklar]
```

Önce komut, sonra dosya, en sonda bayraklar yazılır. Bayrak, `-` ile başlayan ve komutun çalışmasını değiştiren sözcüktür. `saqut help` bunların hepsini terminalde listeler.

## Komutlar

| Komut | Ne yapar |
|---|---|
| `saqut run app.sqt` | programı derler ve çalıştırır |
| `saqut check app.sqt` | hataları gösterir, bir şey çalıştırmaz |
| `saqut build app.sqt -o app` | çalıştırılabilir dosya üretir |
| `saqut bench app.sqt` | programı birkaç kez çalıştırıp ne kadar sürdüğünü gösterir |
| `saqut ir app.sqt` | derleyicinin ürettiği kodu gösterir |
| `saqut exec "3 + 4 * 2"` | komut satırına yazılan kodu çalıştırır |
| `saqut docs` | bu belgeleri terminalde gösterir |
| `saqut lsp`, `saqut dap` | bunları siz değil, [editörler](/tr/editor-setup/) kullanır |

Aşağıdaki örnekler bu programı kullanır:

```saqut title="app.sqt"
int square(x : int) {
    return x * x;
}

int main() {
    let total = 0;
    for (let i = 1; i <= 10; i += 1) {
        total += square(i);
    }
    print(total);
    return 0;
}
```

```text output
385
```

## Çalıştırmadan denetlemek

`check`, dosyadaki ve onun içe aktardığı her dosyadaki hataları arar. Hata yoksa hiçbir şey yazmaz.

```saqut title="broken.sqt"
int main() {
    let age : int = "ten";
    print(age);
    return 0;
}
```

```text error
broken.sqt:2:21: error: cannot initialize int variable `age` with string
```

Sayılar satırı ve sütunu gösterir: 2. satır, 21. sütun. `run` gibi `check` de dosyada bir `main` fonksiyonu ister.

## Çalıştırılabilir dosya üretmek

```sh
saqut build app.sqt -o app
./app
```

`-o` yeni dosyanın adını verir ve zorunludur. Yazılmazsa dosya üretilmez, hata verilir. Yeni dosya kendi başına çalışır; onu başlatmak için `saqut` gerekmez.

Bunun için C++ derleyicisi ya da başka bir araç kurmanız gerekmez; `build`'in ihtiyaç duyduğu her şey `saqut` ile birlikte gelir.

## Süreyi ölçmek

```sh
saqut bench app.sqt
```

```text
app.sqt: 10 runs at -O3
  min     1.6 ms
  median  1.8 ms
  max     1.9 ms
```

Program 10 kez çalışır. `min` en kısa, `max` en uzun, `median` ortadaki süredir. Sizin sayılarınız farklı olur. Derleme süreye katılmaz, programın yazdıkları da gösterilmez. Program 0'dan farklı bir çıkış koduyla biterse ölçüm yapılmaz.

## Süre nereye gidiyor

`--profile` ikinci bir rapor ekler: süreyi hangi tür iş ve hangi fonksiyonlar alıyor. Şu programı alalım:

```saqut title="work.sqt"
int countLetters(text : string) {
    let found = 0;
    for (const c : string in text) {
        if (c == "a") {
            found += 1;
        }
    }
    return found;
}

int main() {
    let total = 0;
    for (let i = 0; i < 300000; i += 1) {
        let line : string = "item " + i.toString() + " banana";
        total += countLetters(line);
    }
    print(total);
    return 0;
}
```

```text output
900000
```

```sh
saqut bench work.sqt --profile
```

```text
work.sqt: 10 runs at -O3
  min     157.0 ms
  median  160.1 ms
  max     183.2 ms

  compile 77.7 ms

  where the time goes
    release              44%
    allocation           31%
    string compare        8%
    string concat         2%
    conversions (as)      2%
    your code            13%

  functions
    countLetters         85%   work.sqt:1
    main                 15%   work.sqt:11
```

Sizin sayılarınız farklı olur.

- `compile`, programın çalışmadan önce derlenme süresidir.
- **where the time goes** (süre nereye gidiyor) işlemci süresini iş türüne göre böler. `your code` sizin yazdığınız komutlardır; `allocation` bellek almak, `release` belleği geri vermektir; `string compare` ve `string concat` metinlerde `==` ve `+` demektir.
- **functions** en çok süre alan fonksiyonları, her birinin başladığı satırla listeler.

Burada sürenin çoğu string üretip bırakmaya gidiyor; programı hızlandırmanın yolu daha az string üretmektir.

Yüzdeler **işlemci süresidir**. `sleep`, kanal ya da kilit için **beklemek** işlemci harcamaz ve **gösterilmez**.

Neredeyse hemen biten bir programda ölçecek kadar örnek toplanamaz:

```text
  too few samples (0) to say where the time goes: the program uses very little CPU time
```

## Komut satırından kod çalıştırmak

`exec`, verdiğiniz metni çalıştırır. Metinde `return` yoksa son satırın değeri yazılır:

```sh
saqut exec "3 + 4 * 2"
```

```text
11
```

[`yield`](/tr/yield/) kullanan bir `for` dizi verir:

```sh
saqut exec 'for (let i = 0; i < 5; i += 1) { yield i * i; }'
```

```text
[0, 1, 4, 9, 16]
```

Metinde `"` ya da `$` varsa metni tek tırnak içine alın; böylece terminal ona dokunmaz. Metin modül içe aktarabilir ve fonksiyon tanımlayabilir:

```sh
saqut exec 'import { readFile } from "fs"; readFile("app.sqt")?.length'
```

Son satırın değeri yoksa, örneğin `print("merhaba")` ise, çıktıya bir şey eklenmez. Struct'lar ve nesneler yazılmaz.

Metinde `return` varsa metin `main`'in içi gibi davranır: ekrana yalnız `print` yazar, `return` de çıkış kodunu verir. Metinde tanımladığınız bir fonksiyonun içindeki `return` sayılmaz.

## Belgeleri okumak

`docs` bu sayfaları terminalde açar; tarayıcı ya da internet gerekmez. Tek başına yazılırsa konuları listeler:

```sh
saqut docs
```

Bir konu yazarsanız o sayfayı, bir fonksiyon adı yazarsanız o fonksiyonun nasıl çağrıldığını ve ne yaptığını gösterir:

```sh
saqut docs fs
saqut docs readFile
```

Büyük ve küçük harf fark etmez: `saqut docs readfile` aynı fonksiyonu bulur. `if` ya da `mutex` gibi dilin kendi sözcükleri de sayfalarına götürür. Metinler İngilizcedir.

## Üretilen kodu görmek

`ir`, derleyicinin fonksiyonlarınızı iyileştirdikten sonra neye çevirdiğini gösterir. Hızı merak ettiğinizde işe yarar; program yazmak için gerekmez. `--fn` tek bir fonksiyon seçer:

```sh
saqut ir app.sqt --fn square
```

```text
define i32 @sqt.square(i32 %x) local_unnamed_addr #1 {
entry:
  %t1 = mul i32 %x, %x
  ret i32 %t1
}
```

`--asm` ile bunun yerine işlemcinin komutlarını görürsünüz. Bir metot, sınıfıyla birlikte yazılır: `--fn Dog.speak`.

## Bayraklar

| Bayrak | Ne yapar |
|---|---|
| `-o <çıktı>` | çalıştırılabilir dosyanın adı (`build`) |
| `-O0`, `-O1`, `-O2`, `-O3` | ne kadar iyileştirileceği; varsayılan `-O3` |
| `--fn <ad>` | yalnız bu fonksiyon (`ir`) |
| `--asm` | işlemci komutları (`ir`) |
| `--profile` | süre nereye gidiyor (`bench`) |
| `--debug` | hata ayıklama bilgisi ve çalışırken ek denetimler |
| `--` | sonrası programınıza gider |
| `--help`, `--version` | yardım metni, sürüm |

Bilinmeyen bayrak hatadır, sessizce geçilmez.

## Programınıza argüman vermek

`--` işaretinden öncekiler `saqut`'un, sonrakiler programınızındır:

```sh
saqut run args.sqt --debug -- girdi.txt --hizli
```

Burada `--debug`'ı `saqut` okur. `girdi.txt` ve `--hizli` programa gider. Yalnız ilk `--` alınır; sonrakiler programa olduğu gibi ulaşır.

Program bunları [`sys`](/tr/sys/) modülündeki `args` ile okur:

```saqut title="args.sqt"
import { args } from "sys";

int main() {
    for (const a : string in args()) {
        print(a);
    }
    print(args().length);
    return 0;
}
```

```text output
0
```

Argümansız başlatılınca `0` yazar. Yukarıdaki komutla `girdi.txt`, `--hizli` ve `2` yazar.

`build` ile üretilen dosyada `--` gerekmez: `./app girdi.txt --hizli`.

## Çıkış kodları

| Kod | Anlamı |
|---|---|
| `main` ne döndürürse | program çalıştı |
| `1` | programda derleme hatası var |
| `2` | komut yanlış yazılmış ya da dosya okunamıyor |
| `101` | program [panic](/tr/errors/) ile durdu |
