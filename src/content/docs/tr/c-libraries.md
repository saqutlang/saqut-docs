---
title: "C Kütüphanesi Kullanma"
description: "Sisteminizde kurulu kütüphaneleri saQut'tan extern bloğuyla çağırın."
---

**Kütüphane**, hazır fonksiyonlardan oluşan bir derlemedir. Bilgisayardaki kütüphanelerin birçoğu C diliyle yazılmıştır: sıkıştırma, veritabanı, matematik. saQut programınız bunları bir `extern` bloğuyla çağırabilir.

## Ne zaman gerekir?

Önce [standart kütüphaneye](/tr/string-members/) bakın. İhtiyacınız orada yoksa ve sistemde o iş için bir kütüphane varsa, örneğin bir görüntü kütüphanesi, C kütüphanesi kullanın.

[SQLite](/tr/sqlite/), [OpenSSL](/tr/openssl/) ve [zlib](/tr/zlib/) için standart kütüphanede hazır modül var, kendiniz bağlamanız gerekmez. Bu sayfa bazılarını yalnız öğretmek için kullanıyor.

Bunun bedeli güvenliktir. saQut kendi kodunuzu denetler ama C kodunu denetleyemez. Gerçek işte kullanmadan önce [programı ne düşürür](#ne-programı-düşürür-ne-düşürmez) bölümünü okuyun. C'yi iyi bilmeniz gerekmez ama fonksiyonun **bildirimine** ihtiyacınız vardır: kütüphanenin belgesinde ya da başlık dosyasında, parametreleri ve tipleriyle yazan satır.

## En küçük örnek

`libm`, Linux'un matematik kütüphanesidir; her sistemde bulunur. İçindeki `hypot` fonksiyonu dik üçgenin uzun kenarını verir.

```saqut title="first.sqt"
extern "libm.so.6" {
    double hypot(x : double, y : double);
}

int main() {
    print(hypot(3.0, 4.0));
    return 0;
}
```

```text output
5
```

`extern` bloğu kütüphane dosyasının adını yazar ve istediğiniz fonksiyonları sıralar. Her satır bir **imzadır**: sonuç tipi, ad ve parametreler, gövde yok. Ardından fonksiyonu ötekiler gibi çağırırsınız.

`saqut build`, bitmiş programın çalışacağı bilgisayarda neye ihtiyaç duyduğunu söyler:

```bash
saqut build first.sqt -o first
```

```text
needs at run time: libm.so.6
```

Bir blok birden çok ad verebilir, `extern "libz.so.1", "libz.so"`. Çalışan ilk ad kullanılır.

## Sayılar ve metin

C'nin kendi sayı tipleri vardır. `extern` bloğunun içinde onlar için `size_t`, `c_long` gibi adlar kullanabilirsiniz; blok dışında değerler sıradan `int`, `long`, `ulong` ve `double`'dır. Sayılar kendiliğinden dönüşmez: `value as long` ya da `value as ulong` yazın.

C'nin metin beklediği yere saQut `string` verilebilir. C'nin döndürdüğü metin yeni bir `string`'e kopyalanır.

```saqut title="text.sqt"
extern "libc.so.6" {
    size_t strlen(text : string);
    c_long labs(value : c_long);
    opt<string> getenv(name : string);
}

int main() {
    print(strlen("hello") as int);
    print(labs(-42 as long));
    print(getenv("SAQUT_NO_SUCH_VARIABLE") ?? "not set");
    return 0;
}
```

```text output
5
42
not set
```

`getenv`, değişken yoksa hiçbir şey döndürmez; bu yüzden sonucu `opt<string>`'tir.

## Tipler

| C'de | saQut'ta |
|---|---|
| `const char *` | `string` |
| `int`, `unsigned` | `int`, `uint` |
| `long` | `c_long` |
| `unsigned long` | `c_ulong` |
| `long long` | `long` |
| `size_t` | `size_t` |
| `signed char` | `i8` |
| `unsigned char` | `byte` |
| `short` | `i16` |
| `unsigned short` | `u16` |
| `float` | `f32` |
| `double` | `double` |
| `bool` | `bool` |
| sayılara işaretçi | dizi |
| içi gizli nesneye işaretçi | `handle` |
| `struct` | `struct` |

**İşaretçi** (pointer), bellekteki bir şeyin adresidir. C tipine sığmayan sayı ve içinde sıfır baytı olan metin, thread'i panikle durdurur.

## Diziler

Sayı dizisi (`byte[]`, `int[]`, `uint[]`, `long[]`, `ulong[]`, `double[]`) C'ye içeriğinin adresi olarak verilir. C'ye uzunluk söylenmez; bu yüzden çoğu fonksiyon onu ikinci parametre olarak alır.

```saqut title="array.sqt"
import { encode } from "utf8";

extern "libz.so.1", "libz.so" {
    c_ulong crc32(crc : c_ulong, data : byte[], length : uint);
}

int main() {
    let data : byte[] = encode("hello");
    print(crc32(0 as ulong, data, data.length as uint).toString());
    return 0;
}
```

```text output
907060870
```

C bir diziye yazacaksa önce `byte.create(n)` ile yeterince büyük açın, sonra yazılan kadarını `slice` ile kesin. Dizinin sonunu aşarak yazan fonksiyon programın belleğini bozar.

## `out`: parametreden gelen sonuç

C fonksiyonları ikinci bir sonucu çoğu zaman sizin bir değişkeninize yazarak verir. O parametreyi hem imzada hem çağrıda `out` ile işaretleyin.

```saqut title="out.sqt"
extern "libm.so.6" {
    double frexp(value : double, out exponent : int);
}

int main() {
    let exponent : int = 0;
    let mantissa : double = frexp(48.0, out exponent);
    print(mantissa);
    print(exponent);
    return 0;
}
```

```text output
0.75
6
```

Değişken, parametreyle birebir aynı tipte bir yerel değişken olmalı ve çağrıdan önce bir değeri bulunmalıdır. `out`; sayılar, `bool`, handle'lar ve aşağıdaki struct'lar için geçerlidir.

## Handle'lar ve kapatma

Birçok kütüphane içini hiç görmediğiniz bir nesne verir: açık dosya, veritabanı. Onu `handle` olarak bildirin. Yanına **kapatıcısını**, yani onu bırakan kodu yazabilirsiniz.

```saqut title="handle.sqt"
import { encode, decode } from "utf8";

extern "libz.so.1", "libz.so" {
    handle GzFile close(file) { gzclose(file); }

    opt<GzFile> gzopen(path : string, mode : string);
    int gzwrite(file : GzFile, data : byte[], length : uint);
    int gzread(file : GzFile, data : byte[], length : uint);
    int gzclose(closes file : GzFile);
}

Result<void> work() {
    let data : byte[] = encode("written through zlib");

    let writing : GzFile = gzopen("note.gz", "wb") else {
        return Error("cannot open note.gz for writing");
    };
    gzwrite(writing, data, data.length as uint);
    writing.close();

    let reading : GzFile = gzopen("note.gz", "rb") else {
        return Error("cannot open note.gz for reading");
    };
    let buffer : byte[] = byte.create(100);
    let count : int = gzread(reading, buffer, buffer.length as uint);
    reading.close();

    print(decode(buffer.slice(0, count))?);
    return;
}

int main() {
    work() catch e {
        print(e.message);
    };
    return 0;
}
```

```text output
written through zlib
```

- `x.close()` kapatıcıyı çalıştırır. İkinci `close()` bir şey yapmaz.
- Handle'ı kendisi kapatan C fonksiyonunu, buradaki `gzclose` gibi, `closes` ile işaretleyin.
- Kapatılmış handle'ın başka her kullanımı thread'i panikle durdurur:

```saqut title="closed.sqt"
extern "libz.so.1", "libz.so" {
    handle GzFile close(file) { gzclose(file); }

    opt<GzFile> gzopen(path : string, mode : string);
    int gzputs(file : GzFile, text : string);
    int gzclose(closes file : GzFile);
}

int main() {
    let file : GzFile = gzopen("a.gz", "wb") else {
        return 1;
    };
    file.close();
    file.close(); // a second close does nothing
    print("closed");
    gzputs(file, "too late");
    return 0;
}
```

```text panic
the handle was already closed
```

Kapatıcısız handle'da (`handle Ad;`) `close()` yoktur; onu yalnız bir `closes` fonksiyonu bitirir.

Bir thread panikle durursa saQut onun sahip olduğu handle'ların kapatıcılarını çalıştırır. Thread normal bittiğinde, `main` bittiğinde ya da panik ettiğinde ve `exit` çağrıldığında **çalıştırmaz**. Açtığınızı kapatın; özellikle verinin diske ulaşması gerekiyorsa.

## `opt` ve `NULL`

C "hiçbir şey" için `NULL` kullanır, örneğin dosya açılamadığında. Bunun olabileceği yere `opt<...>` yazın ve değeri `else` ile çıkarın:

```saqut title="null.sqt"
extern "libz.so.1", "libz.so" {
    handle GzFile close(file) { gzclose(file); }

    opt<GzFile> gzopen(path : string, mode : string);
    int gzclose(closes file : GzFile);
}

int main() {
    let file : GzFile = gzopen("missing/folder.gz", "rb") else {
        print("not opened");
        return 0;
    };
    file.close();
    return 0;
}
```

```text output
not opened
```

İmzada `opt` yokken fonksiyon `NULL` döndürürse thread panik verir. `opt<...>` tipli parametreye `null` verilebilir, C `NULL` alır. Boş dizi `NULL` değildir.

## `frees`: geri vermeniz gereken metin

Bazı fonksiyonlar, sonradan bırakmanız gereken bir metin döndürür. Bırakan fonksiyonu `frees` ile yazın; saQut metni kopyalar, sonra onu çağırır.

```saqut title="frees.sqt"
extern "libc.so.6" {
    string strdup(text : string) frees free;
}

int main() {
    print(strdup("a copy made by C"));
    return 0;
}
```

```text output
a copy made by C
```

## İşaretçiden bayt kopyalama

Metinlerin çoğu için `string` sonuç yeter. Veri sıfır bayt içerebiliyorsa (`string` sonuç ilkinde biter) ya da uzunluk başka bir fonksiyondan geliyorsa yetmez. O zaman işaretçiyi `long` olarak alın ve baytları `memcpy` ile bir diziye kopyalayın:

```saqut title="bytes.sqt"
extern "libc.so.6" {
    long strerror(number : int);
    size_t strlen(text : long);
    long memcpy(target : byte[], source : long, length : size_t);
}

int main() {
    let pointer : long = strerror(2);
    let data : byte[] = byte.create(strlen(pointer) as int);
    memcpy(data, pointer, data.length as ulong);
    print(data.length);
    print(data as string);
    return 0;
}
```

```text output
25
No such file or directory
```

Önce uzunluğu öğrenin ve diziyi o kadar açın: saQut `memcpy`'yi denetleyemez, sonu aşan yazma belleği bozar. Hemen kopyalayın; kütüphaneye yapılacak başka bir çağrı işaretçiyi geçersiz kılabilir.

## `borrowed`: size ait olmayan handle

Bir fonksiyon başkasına ait bir handle döndürebilir. Önüne `borrowed` yazın: kapatıcısı hiç çalışmaz, `close()` demek paniktir. saQut onun için bir şey saklamaz; çok sayıda almak belleği büyütmez.

Aynı adres size sizinki olarak da verildiyse, ödünç değer sizin handle'ınızı gösterir ve üzerindeki `close()` o handle'ı kapatır. Ödünç değeri `move` etmek sahipliği taşımaz.

```saqut title="borrowed.sqt"
extern "libsqlite3.so.0" {
    handle Db close(db) { sqlite3_close(db); }
    handle Statement close(statement) { sqlite3_finalize(statement); }

    int sqlite3_open(path : string, out db : opt<Db>);
    int sqlite3_prepare_v2(db : Db, sql : string, length : int,
                           out statement : opt<Statement>, tail : opt<long[]>);
    borrowed Db sqlite3_db_handle(statement : Statement);
    int sqlite3_step(statement : Statement);
    int sqlite3_column_int(statement : Statement, column : int);
    string sqlite3_errmsg(db : Db);
    int sqlite3_close(closes db : Db);
    int sqlite3_finalize(closes statement : Statement);
}

Result<void> work() {
    let opened : opt<Db> = null;
    sqlite3_open(":memory:", out opened);
    let db : Db = opened else {
        return Error("no memory for the database");
    };

    let prepared : opt<Statement> = null;
    sqlite3_prepare_v2(db, "select 6 * 7", -1, out prepared, null);
    let statement : Statement = prepared else {
        return Error(sqlite3_errmsg(db));
    };

    // the database belongs to whoever opened it: this value must not close it
    let owner : Db = sqlite3_db_handle(statement);
    print(sqlite3_errmsg(owner));

    sqlite3_step(statement);
    print(sqlite3_column_int(statement, 0));
    statement.close();
    db.close();
    return;
}

int main() {
    work() catch e {
        print(e.message);
    };
    return 0;
}
```

```text output
not an error
42
```

Örnek, ihtiyaç duymadığı bir işaretçi için `opt<long[]>` tipine `null` veriyor.

## C struct'ları

Blok içindeki `struct`, C'nin kullandığı bellek yerleşimine sahiptir. Alanları C başlığındaki sırayla yazın. C'ye her zaman bir kopya gider, kendi nesneniz değil.

```saqut title="struct.sqt"
extern "libc.so.6" {
    struct Tm {
        second : int;
        minute : int;
        hour : int;
        day : int;
        month : int;
        year : int;
        weekday : int;
        yearday : int;
        dst : int;
        offset : c_long;
        zone : string;
    }
    opt<Tm> gmtime(time : long[]);
}

int main() {
    let when : long[] = [86400];
    let parts : Tm = gmtime(when) else {
        return 1;
    };
    print(1900 + parts.year);
    print(parts.day);
    print(parts.zone);
    return 0;
}
```

```text output
1970
2
GMT
```

Yukarıdaki fonksiyon C'nin kendi struct'ının adresini döndürür, saQut onu kopyalar. Struct sınırı şöyle geçer:

- `f(r : Ad)`: C bir kopya alır; yazdığı atılır.
- `f(out r : Ad)`: çağrıdan sonra `r`, C'nin yazdıklarını taşıyan yeni bir struct'tır.
- `Ad f()` ya da `opt<Ad> f()`: C'nin gösterdiği struct'ın kopyası.
- `Ad f() frees g`: aynısı, ardından `g` C'nin belleğini bırakır.

`string` alan yalnız C'den gelen struct'ta olabilir, buradaki `zone` gibi.

Büyük bir struct ya da C **union**'ı (aynı belleği paylaşan alanlar) için boyutu bayt olarak ve gereken her alanın yerini yazın:

```saqut title="union.sqt"
extern "libc.so.6" {
    struct Number(8) {
        value : double at 0;
        bits : ulong at 0;
    }
    long memcpy(out target : Number, source : double[], length : size_t);
}

int main() {
    let number : Number = {value = 0.0, bits = 0 as ulong};
    let source : double[] = [1.0];
    memcpy(out number, source, 8 as ulong);
    print(number.value);
    print(number.bits.toString());
    return 0;
}
```

```text output
1
4607182418800017408
```

`memcpy` bayt kopyalar. Burada struct'a `1.0` sayısını yazar; iki alan aynı sekiz baytı iki ayrı biçimde okur. C'ye böyle bir struct gönderilirken alanlar bildirdiğiniz sırayla yazılır; sonraki alan, yerini paylaştığı öncekini ezer. Boyutu ve yerleri başlıktan alın (`sizeof`, `offsetof`); yanlış sayı yakalanmaz.

## Kütüphanenin hataları

C'de hata bildirmenin ortak bir yolu yoktur. Biri `false`, biri `NULL`, biri sayı döndürür. Her sonucu denetleyin ve başarısızlığı bir [`Result`](/tr/errors/) yapın:

```saqut title="errors.sqt"
extern "libsqlite3.so.0" {
    handle Db close(db) { sqlite3_close(db); }

    int sqlite3_open(path : string, out db : opt<Db>);
    int sqlite3_exec(db : Db, sql : string, callback : opt<long[]>, argument : opt<long[]>,
                     message : opt<long[]>);
    int sqlite3_extended_errcode(db : Db);
    string sqlite3_errmsg(db : Db);
    int sqlite3_close(closes db : Db);
}

Result<void> run(db : Db, sql : string) {
    if (sqlite3_exec(db, sql, null, null, null) != 0) {
        // ask right away, before anything else is called
        let code : int = sqlite3_extended_errcode(db);
        let message : string = sqlite3_errmsg(db);
        return Error(message, ErrorType.InvalidArgument, code as string);
    }
    return;
}

int main() {
    let opened : opt<Db> = null;
    sqlite3_open(":memory:", out opened);
    let db : Db = opened else {
        return 1;
    };
    run(db, "selec 1") catch e {
        print(e.message);
        print(e.code);
    };
    db.close();
    return 0;
}
```

```text output
near "selec": syntax error
1
```

Kütüphanenin hata iletisini başarısız çağrının **hemen ardından**, araya döngü ya da saQut fonksiyonu çağrısı koymadan okuyun. Kütüphaneler son hatayı her işletim sistemi thread'i için ayrı tutar; saQut thread'i bu noktalarda başka birine geçebilir. C'nin `errno` değişkeni henüz okunamıyor; kütüphanenin kendi hata fonksiyonları varsa onları kullanın.

## Bulunmayabilecek kütüphane

`optional` yazılmazsa kütüphanesi ya da fonksiyonu eksik olan program başlamaz ve ileti denenen her yeri sayar. Program kütüphane olmadan da çalışabiliyorsa bir adla `extern optional` yazın ve kendiniz yükleyin:

```saqut title="optional.sqt"
extern optional "libnot-installed.so.1" as extra {
    int extra_version();
}

int main() {
    extra.load() catch e {
        print("running without the extra library");
        print(e.type.toString());
        return 0;
    };
    print(extra_version());
    return 0;
}
```

```text output
running without the extra library
NotFound
```

`main`'den önce hiçbir şey yüklenmez. `load()` bir `Result` döndürür; başarılı bir `load()`'dan önce bloktan fonksiyon çağırmak paniktir. Yalnız yeni sürümlerde bulunan fonksiyonlar ikinci bir `optional` blokta durabilir.

## Kütüphane nerede aranır

1. Sistemin kütüphane yerleri.
2. Programın klasörü ve onun `lib/` klasörü. `saqut run`'da bu kaynak dosyanın klasörü, derlenmiş programda ikilinin klasörüdür.
3. Derleyicinin `lib` klasörü (yalnız `saqut run`).

Bulunduğunuz dizin ayrıca aranmaz. `/` ile başlayan ad tam yoldur, olduğu gibi kullanılır; `/` içeren başka bir ad derleme hatasıdır. Kütüphane ancak bloktaki **bütün** fonksiyonlar içinde varsa kabul edilir. `saqut check` ve editör kütüphane açmaz.

## Thread'ler

- C çağrısı, dönene kadar üzerinde çalıştığı işletim sistemi thread'ini tutar. Tek bir çağrı 10 milisaniyeyi geçerse saQut, öteki saQut thread'leri sürsün diye yeni bir işletim sistemi thread'i açar. Yalnız çağıran bekler.
- `main` normal biterken süren C çağrıları beklenir. `main`'de panikten ya da `exit`'ten sonra süreç hemen biter.
- `extern` bloğu olan programda `main`, sürecin ilk işletim sistemi thread'inde kalır; bazı kütüphaneler bunu ister.
- Handle, onu alan thread'indir. Başkasına `move` ile verin; `copy` ile verirseniz öteki kullanabilir ama sahip değişmez. Handle bir `struct` içinde taşınır:

```saqut title="thread.sqt"
extern "libz.so.1", "libz.so" {
    handle GzFile close(file) { gzclose(file); }

    opt<GzFile> gzopen(path : string, mode : string);
    int gzputs(file : GzFile, text : string);
    int gzclose(closes file : GzFile);
}

struct Job {
    file : GzFile;
}

void writer(job : Job, done : channel<bool>) {
    gzputs(job.file, "written by another thread\n");
    job.file.close();
    done.send(true);
}

int main() {
    let file : GzFile = gzopen("job.gz", "wb") else {
        return 1;
    };
    let job : Job = {file = file};
    let done : channel<bool> = channel<bool>(1);
    spawn writer(move job, done);
    done.receive();
    print("done");
    return 0;
}
```

```text output
done
```

Class başka thread'e gönderilemez. Handle'ı saran class handle'ı verir, alan taraf onu yeniden sarar.

## Programınızın geri kalanına açmak

`extern` bloğu ve handle'ları yalnız yazıldıkları dosyada vardır, `export` edilemez. Öteki dosyalara sıradan fonksiyon ya da class verin. Blok bu dosyadadır:

```saqut title="gz.sqt" module
extern "libz.so.1", "libz.so" {
    handle GzFile close(file) { gzclose(file); }

    opt<GzFile> gzopen(path : string, mode : string);
    int gzputs(file : GzFile, text : string);
    int gzclose(closes file : GzFile);
}

export class GzWriter {
    private file : GzFile;

    GzWriter(file : GzFile) {
        this.file = file;
    }

    public void line(text : string) {
        gzputs(this.file, text + "\n");
    }

    public Result<void> close() {
        if (gzclose(this.file) != 0) {
            return Error("could not finish the file", ErrorType.Other);
        }
        return;
    }
}

export Result<GzWriter> createGz(path : string) {
    let file : GzFile = gzopen(path, "wb") else {
        return Error("cannot create " + path);
    };
    return new GzWriter(file);
}
```

Onu kullanan dosya yalnız `createGz` ve `GzWriter`'ı görür:

```saqut title="wrap.sqt"
import { createGz, GzWriter } from "gz.sqt";

Result<void> work() {
    let out : GzWriter = createGz("log.gz")?;
    out.line("first line");
    out.close()?;
    print("saved");
    return;
}

int main() {
    work() catch e {
        print(e.message);
    };
    return 0;
}
```

```text output
saved
```

`export struct`'ın handle tipinde bir alanı olabilir; böylece handle taşınır ama öteki dosyalardaki kod içini kullanamaz.

## Ne programı düşürür, ne düşürmez

**Bir hata değeri alırsınız, program sürer:**

- C fonksiyonu başarısızlığı sonucunda söyler, siz onu `Error` yaparsınız.
- `optional` bloğun `load()`'u başarısız olur.

**Thread panikle durur** (`main`'de olursa program biter):

- Kapatılmış handle'ı kullanmak ya da `borrowed` olanı kapatmak.
- İmzada `opt` olmayan yere `NULL`.
- C tipine sığmayan sayı ya da sıfır baytlı metin.
- Yüklenmemiş `optional` bloktan çağrı.

**Program hiç başlamaz:**

- `optional` olmayan bir bloğun kütüphanesi ya da fonksiyonu eksiktir.

**Bütün program çöker ve hiçbir şey yakalayamaz.** saQut'un güvencesi burada biter:

- C kodunun içindeki hata: geçersiz adres, `abort()`, belleği iki kez bırakma.
- C'nin, verdiğiniz dizinin ya da struct'ın sonunu aşarak yazması.
- **Yanlış imza**: eksik parametre ya da yanlış tip. Derleyici imzayı kütüphaneyle **karşılaştıramaz**. Sonuç çökme ya da sessizce yanlış bir değer olabilir.
- Yığınını tüketecek kadar derin özyineleme yapan C kodu.

Kütüphane programınızla aynı bellekte çalışır. Güvenmiyorsanız çağrıları ayrı küçük bir programa koyup [`exec`](/tr/process/#exec) ile çalıştırın: çökerse yalnız o biter.

## Blokta kullanılan sözcükler

- `int f(x : int);`: kütüphanenin bir fonksiyonu.
- `handle Ad;`: içi gizli bir nesne.
- `handle Ad close(x) { ... }`: kapatıcısıyla birlikte.
- `closes x : Ad`: bu çağrı handle'ı kapatır.
- `borrowed Ad f();`: dönen handle başkasınındır.
- `out x : T`: C sonucu `x`'e yazar.
- `opt<T>`: değer `NULL` olabilir.
- `string f() frees g;`: dönen metni `g` ile bırak.
- `struct Ad { ... }`: C yerleşimli struct.
- `struct Ad(boyut) { alan : T at ofset; }`: yerleri elle yazılmış struct.
- `f32 i8 i16 u16 c_long c_ulong size_t`: C'nin sayı tipleri.

Bir fonksiyonun en çok 32 parametresi olabilir.

## Henüz olmayanlar

C'nin saQut fonksiyonu çağırması (callback), değişken sayıda argüman alan fonksiyonlar, struct içinde sabit boyutlu dizi, struct dizisi, değerle geçen struct ve kütüphanenin çağrıdan sonra sakladığı struct ya da tampon. Bloktaki bir fonksiyon değer olarak kullanılamaz, doğrudan `spawn` edilemez.
