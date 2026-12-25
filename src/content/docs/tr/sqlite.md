---
title: "sqlite"
description: "SQLite kütüphanesiyle tek dosyalık veritabanı."
tableOfContents:
  maxHeadingLevel: 4
---

**Veritabanı**, veriyi tablolarda tutar; onu SQL diliyle istersiniz. SQLite tek dosyalık bir veritabanıdır: başlatılacak bir sunucu yoktur. `sqlite` modülü böyle bir dosyayı ya da `":memory:"` adıyla bellekte bir veritabanını açar.

## Başvuru

Her ad için `"sqlite"` modülünden import gerekir; metotlar istemez.

**Hata tipleri**: başarısızlık SQLite'ın iletisini taşır; `e.code` SQLite'ın sonuç kodunu metin olarak tutar. Tür koda göre belirlenir:

| Ne oldu | `type` |
|---|---|
| yanlış SQL, yanlış sıra numarası | `InvalidArgument` |
| birincil anahtar ya da tekil değer zaten var | `AlreadyExists` |
| başka bir kısıt, bozuk dosya | `InvalidData` |
| veritabanı kilitli kaldı | `TimedOut` |
| izin yok, salt okunur | `PermissionDenied` |
| dosya açılamıyor | `NotFound` |
| öteki her şey | `Other` |

Veritabanı, onu açan thread'de kalır.

### openDatabase

```saqut signature
Result<Database> openDatabase(path : string)
```

Dosyayı açar ya da oluşturur. Kilitli veritabanı 5 saniyeye kadar beklenir.

**Parametreler**

- **path** (`string`): dosya ya da `":memory:"`

**Dönüş**: bir [`Database`](/tr/sqlite/#database).

**Hatalar**: Dosya açılamaz.

**Hata tipi**: Kütüphanenin nedenine göre; yukarıdaki tabloya bakın.

### Database

```saqut signature
class Database {}
```

Açık bir veritabanı. `openDatabase` üretir.

#### Database.execute

```saqut signature
Result<int> execute(
    sql : string,
    values : Value[]
)
```

Bir cümleyi sonuna kadar çalıştırır ve değişen satır sayısını verir. Ürettiği satırlar atılır.

**Parametreler**

- **sql** (`string`): tam olarak bir SQL cümlesi
- **values** (`Value[]`): her `?` için sırayla bir değer; yoksa `[]`

**Dönüş**: değişen satır sayısı.

**Hatalar**: Veritabanı kapalı, SQL yanlış ya da birden fazla cümle içeriyor, değer sayısı `?` sayısıyla uyuşmuyor ya da SQLite reddediyor.

**Hata tipi**: Kütüphanenin nedenine göre; yukarıdaki tabloya bakın.

#### Database.query

```saqut signature
Result<Rows> query(
    sql : string,
    values : Value[]
)
```

Bir cümleyi çalıştırır ve satırlarını verir.

**Parametreler**

- **sql** (`string`): tam olarak bir SQL cümlesi
- **values** (`Value[]`): her `?` için sırayla bir değer; yoksa `[]`

**Dönüş**: [`Rows`](/tr/sqlite/#rows).

**Hatalar**: Veritabanı kapalı, SQL yanlış ya da birden fazla cümle içeriyor, değer sayısı `?` sayısıyla uyuşmuyor ya da SQLite reddediyor.

**Hata tipi**: Kütüphanenin nedenine göre; yukarıdaki tabloya bakın.

#### Database.transaction

```saqut signature
Result<void> transaction(
    work : Result<void>()
)
```

`work`'ü tek birim olarak çalıştırır: yaptığı her şey kalır ya da hata döndürürse hiçbiri. İç içe işlem reddedilir.

**Parametreler**

- **work** (`Result<void>()`): çalıştırılacak cümleler

**Hatalar**: `work`'ün hatası ya da işlemi başlatma veya bitirme hatası.

**Hata tipi**: Kütüphanenin nedenine göre; yukarıdaki tabloya bakın.

#### Database.lastInsertId

```saqut signature
Result<long> lastInsertId()
```

SQLite'ın son eklenen satıra verdiği satır numarası.

**Dönüş**: numara.

**Hatalar**: Veritabanı kapalı.

**Hata tipi**: `Closed`.

#### Database.close

```saqut signature
void close()
```

Veritabanını ve hâlâ açık olan satırları kapatır. İkinci çağrı bir şey yapmaz.

### Rows

```saqut signature
class Rows {}
```

Bir sorgunun satırları. İlkini okumadan önce `next` çağırın.

#### Rows.next

```saqut signature
Result<bool> next()
```

Sonraki satıra geçer.

**Dönüş**: son satırdan sonra `false`.

**Hatalar**: Satırlar kapalı ya da SQLite başarısız.

**Hata tipi**: Kapalı satırlarda `Closed`, ötekilerde yukarıdaki tabloya göre.

#### Rows.columnCount

```saqut signature
Result<int> columnCount()
```

Sütun sayısı.

**Dönüş**: sayı.

**Hatalar**: Satırlar kapalı.

**Hata tipi**: `Closed`.

#### Rows.columnName

```saqut signature
Result<string> columnName(column : int)
```

Bir sütunun adı.

**Parametreler**

- **column** (`int`): sütun, 0'dan başlar

**Dönüş**: ad.

**Hatalar**: Satırlar kapalı ya da böyle bir sütun yok.

**Hata tipi**: `Closed` ya da `InvalidArgument`.

#### Rows.columnType

```saqut signature
Result<ColumnType> columnType(column : int)
```

Geçerli satırdaki değerin tipi.

**Parametreler**

- **column** (`int`): sütun, 0'dan başlar

**Dönüş**: bir [`ColumnType`](/tr/sqlite/#columntype).

**Hatalar**: Satırlar kapalı, geçerli satır ya da sütun yok.

**Hata tipi**: `Closed` ya da `InvalidArgument`.

#### Rows.isNull

```saqut signature
Result<bool> isNull(column : int)
```

Değerin SQL `NULL` olup olmadığı.

**Parametreler**

- **column** (`int`): sütun, 0'dan başlar

**Dönüş**: `NULL` ise `true`.

**Hatalar**: `columnType` ile aynı.

**Hata tipi**: `Closed` ya da `InvalidArgument`.

#### Rows.getInt

```saqut signature
Result<int> getInt(column : int)
```

Değeri `int` olarak verir. Sığan bir tam sayı olmalıdır.

**Parametreler**

- **column** (`int`): sütun, 0'dan başlar

**Dönüş**: değer.

**Hatalar**: Satırlar kapalı, geçerli satır yok, böyle bir sütun yok ya da değer `NULL` veya başka tipte.

**Hata tipi**: Kapalı satırlarda `Closed`, geçerli satır ya da sütun yoksa `InvalidArgument`, tip uyuşmazsa `InvalidData`.

#### Rows.getLong

```saqut signature
Result<long> getLong(column : int)
```

Değeri `long` olarak verir.

**Parametreler**

- **column** (`int`): sütun, 0'dan başlar

**Dönüş**: değer.

**Hatalar**: Satırlar kapalı, geçerli satır yok, böyle bir sütun yok ya da değer `NULL` veya başka tipte.

**Hata tipi**: Kapalı satırlarda `Closed`, geçerli satır ya da sütun yoksa `InvalidArgument`, tip uyuşmazsa `InvalidData`.

#### Rows.getDouble

```saqut signature
Result<double> getDouble(column : int)
```

Değeri `double` olarak verir. Tam sayı sütunu da kabul edilir.

**Parametreler**

- **column** (`int`): sütun, 0'dan başlar

**Dönüş**: değer.

**Hatalar**: Satırlar kapalı, geçerli satır yok, böyle bir sütun yok ya da değer `NULL` veya başka tipte.

**Hata tipi**: Kapalı satırlarda `Closed`, geçerli satır ya da sütun yoksa `InvalidArgument`, tip uyuşmazsa `InvalidData`.

#### Rows.getText

```saqut signature
Result<string> getText(column : int)
```

Metin değeri. Sıfır baytları korunur.

**Parametreler**

- **column** (`int`): sütun, 0'dan başlar

**Dönüş**: değer.

**Hatalar**: Satırlar kapalı, geçerli satır yok, böyle bir sütun yok ya da değer `NULL` veya başka tipte.

**Hata tipi**: Kapalı satırlarda `Closed`, geçerli satır ya da sütun yoksa `InvalidArgument`, tip uyuşmazsa `InvalidData`.

#### Rows.getBytes

```saqut signature
Result<byte[]> getBytes(column : int)
```

İkili değer (blob).

**Parametreler**

- **column** (`int`): sütun, 0'dan başlar

**Dönüş**: değer.

**Hatalar**: Satırlar kapalı, geçerli satır yok, böyle bir sütun yok ya da değer `NULL` veya başka tipte.

**Hata tipi**: Kapalı satırlarda `Closed`, geçerli satır ya da sütun yoksa `InvalidArgument`, tip uyuşmazsa `InvalidData`.

#### Rows.close

```saqut signature
void close()
```

Sorguyu son satırdan önce bitirir. İkinci çağrı bir şey yapmaz.

### value

```saqut signature
Value value(number : int)
Value value(number : long)
Value value(number : double)
Value value(text : string)
Value value(data : byte[])
```

Bir `?` işareti için `int`, `long`, `double`, `string` ya da `byte[]` değerinden bir değer.

**Parametreler**

- **number** (`int`): sayı; `long` ve `double` da olur
- **text** (`string`): metin
- **data** (`byte[]`): ikili veri

**Dönüş**: bir [`Value`](/tr/sqlite/#value-class).

### nullValue

```saqut signature
Value nullValue()
```

SQL `NULL` değeri.

**Dönüş**: bir `Value`.

### Value class

```saqut signature
class Value {}
```

Bir `?` işaretine giden şey. `value` ya da `nullValue` ile üretin; metotlar geri okur.

#### Value.type

```saqut signature
ColumnType type()
```

Değerin türü.

#### Value.integer

```saqut signature
long integer()
```

Tam sayı; başka türde 0.

#### Value.real

```saqut signature
double real()
```

Ondalıklı sayı; başka türde 0.0.

#### Value.bytes

```saqut signature
byte[] bytes()
```

Metnin ya da blob'un baytları; değilse boş.

### ColumnType

```saqut signature
enum ColumnType {
    Integer,
    Real,
    Text,
    Blob,
    Null
}
```

Veritabanındaki bir değerin türü.

**Değerler**

- **Integer**: tam sayı
- **Real**: ondalıklı sayı
- **Text**: metin
- **Blob**: ikili veri
- **Null**: değer yok

## İlk örnek

```saqut title="people.sqt"
import { openDatabase, value, Database, Rows } from "sqlite";

Result<void> work() {
    let db : Database = openDatabase(":memory:")?;
    db.execute("create table person (name text, age int)", [])?;
    db.execute("insert into person values (?, ?)", [value("Ada"), value(36)])?;
    let rows : Rows = db.query("select name, age from person", [])?;
    while (rows.next()?) {
        print(rows.getText(0)? + " " + (rows.getInt(1)? as string));
    }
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
Ada 36
```

`?` işareti olmayan cümle de listeyi ister: boş liste yazın, `db.execute(sql, [])`.

**SQL metnini veriden asla kurmayın.** Değerin gideceği yere `?` yazın ve değeri listede verin. Yoksa `O'Brien` gibi bir ad cümleyi bozar, kötü niyetli bir metin de cümlenin yaptığını değiştirebilir.

## Ya hep ya hiç

Birbirine bağlı değişiklikleri `transaction` içinde çalıştırın. Burada ikinci ekleme başarısız olur, bu yüzden ilki de geri alınır.

```saqut title="pay.sqt"
import { openDatabase, value, Database, Rows } from "sqlite";

Result<void> work() {
    let db : Database = openDatabase(":memory:")?;
    db.execute("create table account (name text unique, money int)", [])?;
    db.transaction(Result<void>() {
        db.execute("insert into account values (?, ?)", [value("Ada"), value(10)])?;
        db.execute("insert into account values (?, ?)", [value("Ada"), value(20)])?;
        return;
    }) catch e {
        print(e.type);
    };
    let rows : Rows = db.query("select count(*) from account", [])?;
    rows.next()?;
    print(rows.getInt(0)?);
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
AlreadyExists
0
```

## Kütüphane bulunamazsa

Modül `libsqlite3.so.0` kütüphanesini program başlarken arar; yalnız modülü import eden programlarda. Sırayla bakılan yerler:

1. sistemin kütüphane yerleri,
2. programınızın klasörü ve onun `lib/` klasörü,
3. saQut paketinin içinden gelen kopya (yalnız `saqut run`).

Hiçbirinde yoksa program başlamaz; ileti kütüphaneyi ve denenen her yeri yazar.

`saqut build` paketin içine bakmaz. Programın neye ihtiyaç duyduğunu yazar; o kütüphane programı çalıştıran bilgisayarda kurulu olmalı ya da programın yanına veya yanındaki `lib/` klasörüne konmalıdır.
