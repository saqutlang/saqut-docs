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
| `saqut check app.sqt` | dosyanın ve içe aktardığı dosyaların hatalarını ve uyarılarını gösterir, bir şey çalıştırmaz; dosyada `main` olması gerekmez |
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

**Uyarı**, büyük olasılıkla yanlış olan ama programı durdurmayan bir şeyi gösterir, örneğin [yok sayılan bir `Result`](/tr/errors/#yok-sayılan-result). `check`, `run` ve `build` uyarıları gösterir. `run` onları program başlamadan önce hata çıktısına yazar; programın yazdıkları ve çıkış kodu değişmez.

## Çalıştırılabilir dosya üretmek

```sh
saqut build app.sqt -o app
./app
```

`-o` yeni dosyanın adını verir ve zorunludur. Yazılmazsa dosya üretilmez, hata verilir. Yeni dosya kendi başına çalışır; onu başlatmak için `saqut` gerekmez.

Bunun için C++ derleyicisi ya da başka bir araç kurmanız gerekmez; `build`'in ihtiyaç duyduğu her şey `saqut` ile birlikte gelir.

### Hedef işlemciyi seçmek

Yeni işlemcilerin daha çok komutu vardır ve bunları kullanan program daha hızlı olabilir. Ama eski bir bilgisayarda çalışmaz. `--cpu`, çalıştırılabilir dosyanın hangi işlemciler için üretileceğini seçer:

```sh
saqut build app.sqt -o app --cpu v3
```

| Ad | Program nerede çalışır |
|---|---|
| `v1` | her 64 bit x86 bilgisayarda; `--cpu` yazmazsanız bu kullanılır |
| `v2`, `v3`, `v4` | x86-64'ün daha yeni düzeyleri; her biri bir öncekine komut ekler |
| `skylake`, `znver3` | Intel Skylake, AMD Zen 3 ve aynı komutları olan işlemciler |
| `native` | derlemeyi yaptığınız bilgisayarınki gibi işlemcilerde |

Bilgisayarda programın istediği bir şey yoksa program açılır açılmaz 102 çıkış koduyla durur ve neyin eksik olduğunu söyler. Örneğin `--cpu v4` ile derlenen program, AVX-512 olmayan bir bilgisayarda:

```text
this program needs an x86-64-v4 processor (missing: avx512f, avx512bw, avx512cd, avx512dq, avx512vl); build it with --cpu v1
```

Programın nerede çalışacağını bilmiyorsanız `--cpu` yazmayın. `run`, `bench` ve `exec` bunu almaz: onlar zaten bilgisayarınızın işlemcisini kullanır. [`ir`](/tr/cli/#üretilen-kodu-görmek) de alır.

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

Köşeli parantezle yazılan dizi de yazdırılır:

```sh
saqut exec '[1, 2]'
```

```text
[1, 2]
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

## Derleyici neyi iyileştirdi

`ir --why` kodu yazdırmaz. Neyin hızlandırıldığını, neyin hızlandırılamadığını satır satır anlatır. `+` ile başlayan satır yapılan, `-` ile başlayan satır yapılamayan iştir. Şu programı ele alalım:

```saqut title="why.sqt"
void addInto(target : int[], source : int[]) {
    for (let i = 0; i < target.length; i += 1) {
        target[i] += source[i];
    }
}

int main() {
    let a : int[] = [1, 2, 3, 4];
    let b : int[] = [10, 20, 30, 40];
    addInto(a, b);
    print(a.toString());
    return 0;
}
```

```text output
[11, 22, 33, 44]
```

```sh
saqut ir why.sqt --why
```

```text
why.sqt
    2 | for (let i = 0; i < target.length; i += 1) {
        + moved out of the loop: work that is the same in every round
        - a value is read again in every round: the loop may change it
        + vectorized: 8 values at a time
    3 | target[i] += source[i];
        + moved out of the loop: work that is the same in every round
        - a value is read again in every round: it is only read under a condition
        - a value is read again in every round: the loop may change it
   10 | addInto(a, b);
        - not inlined: 'addInto' is too big (LLVM's cost 430, limit 325)
   11 | print(a.toString());
        + inlined: 'toString<int>' is copied here instead of being called
```

Bir sözcüğe dikkat edin. **Vectorized**, döngünün tek adımda birkaç elemanı birden işlemesi demektir. Böyle işaretlenen bir döngü, program çalışırken yine tek tek yürüyebilir: üzerinde çalıştığı diziler bellekte üst üste biniyorsa öyle olur; program bunu döngü başlamadan denetler.

`--why`, `ir` komutuna aittir; `--asm` ya da `--debug` ile birlikte kullanılmaz.

## perf için fonksiyon adları

`perf`, çalışan bir programın işlemci süresini nerede harcadığını ölçen bir Linux aracıdır; ayrıca kurulur. Programınızın makine kodu `saqut` çalışırken üretildiği için, fonksiyonlarınızın adlarını kendi başına bilemez. `--perf` bu adları `perf`'in baktığı yere, `/tmp/perf-<numara>.map` dosyasına yazar. Yukarıdaki `work.sqt` programıyla:

```sh
perf record saqut run work.sqt --perf
perf report --stdio --sort symbol
```

Raporun ilk satırları şöyle görünür; gerisi burada gösterilmedi:

```text
     9.12%  [.] countLetters
     7.35%  [.] rt_string_eq
     5.51%  [.] rt_string_slice
     4.94%  [.] rt_release_dead
     4.27%  [.] saqut::rt::heapAllocSlow(saqut::rt::Heap*, unsigned long, saqut::rt::BlockKind)
     4.20%  [.] main
     3.08%  [.] rt_new
     2.67%  [.] rt_string_loop_entry
```

`countLetters` ve `main` sizin fonksiyonlarınızdır; `rt_` ya da `saqut::` ile başlayan adlar saQut'un kendisine aittir. Sizdeki sayılar farklı olur. `--perf`, `run` komutuna aittir.

## Derleme süresi nereye gidiyor

`build --trace` çalıştırılabilir dosyayı her zamanki gibi üretir, ardından derlemenin her adımının ne kadar sürdüğünü, iyileştirmenin hangi parçalarının ve hangi fonksiyonların en uzun sürdüğünü yazar:

```sh
saqut build app.sqt -o app --trace
```

```text
compile time 75.8 ms; percentages are of this

stages
  read and parse                                  3.9 ms   5.2%  █
  type check                                      1.2 ms   1.6%
  HeavyIR, LightIR                                0.5 ms   0.6%
  to LLVM IR                                      1.7 ms   2.2%
  LLVM optimize                                   9.7 ms  12.8%  ██
  machine code                                    8.5 ms  11.2%  ██
  link                                           49.2 ms  64.9%  █████████
  other                                           1.1 ms   1.5%

slowest LLVM passes (optimization only)
  simplifycfg                                     2.8 ms   3.6%  █
  instcombine                                     0.9 ms   1.2%
  inline                                          0.5 ms   0.6%
  indvars                                         0.3 ms   0.4%
  early-cse                                       0.3 ms   0.4%
  loop-unroll-full                                0.3 ms   0.4%
  sroa                                            0.3 ms   0.4%
  ipsccp                                          0.3 ms   0.4%

slowest functions (LLVM optimization only, not machine code)
  square                   app.sqt:1              3.8 ms   5.0%  █
  main                     app.sqt:5              3.4 ms   4.5%  █
  saqut.entry              compiler               0.4 ms   0.5%
  saqut_entry              compiler               0.4 ms   0.5%
  main                     compiler               0.3 ms   0.4%
```

Süreler çalıştırmadan çalıştırmaya, bilgisayardan bilgisayara değişir. `--trace`, `build` komutuna aittir.

## Bayraklar

| Bayrak | Ne yapar |
|---|---|
| `-o <çıktı>` | çalıştırılabilir dosyanın adı (`build`) |
| `-O0`, `-O1`, `-O2`, `-O3` | ne kadar iyileştirileceği; varsayılan `-O3` |
| `--fn <ad>` | yalnız bu fonksiyon (`ir`) |
| `--asm` | işlemci komutları (`ir`) |
| `--profile` | süre nereye gidiyor (`bench`) |
| `--why` | neyin iyileştirildiği, neyin iyileştirilemediği (`ir`) |
| `--perf` | Linux `perf` için fonksiyon adları (`run`) |
| `--trace` | derleme süresi nereye gitti (`build`) |
| `--cpu <ad>` | kodun hangi işlemci için üretileceği (`build`, `ir`) |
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
| `102` | derlenmiş program [daha yeni bir işlemci](/tr/cli/#hedef-işlemciyi-seçmek) istiyor |
