---
title: "time"
description: "Saatler, tarihler, tarih metinleri, saat dilimleri ve süreler."
tableOfContents:
  maxHeadingLevel: 4
---

`time` modülünde iki saat, bir tarih tipi, metin biçimleri ve saat dilimleri vardır.

## Başvuru

Her ad `"time"`'dan import ister; metotlar istemez. Takvim Miladi takvimdir, artık saniye yoktur.

**Hata tipleri**: her giriş [hatasının](/tr/errors/) `type` değerini söyler.

### now

```saqut signature
DateTime now()
```

Şu an, bilgisayarın saat diliminde.

### utcNow

```saqut signature
DateTime utcNow()
```

Şu an, UTC olarak.

### newDate

```saqut signature
Result<DateTime> newDate(
    year : int,
    month : int,
    day : int
)
```

Bir günün UTC gece yarısı.

**Parametreler**

- **year** (`int`): 1-9999
- **month** (`int`): 1-12
- **day** (`int`): o ayda var olan bir gün

**Hatalar**: Gün yoktur ya da bir sayı aralık dışıdır.

**Hata tipi**: `InvalidArgument`.

### newDateTime

```saqut signature
Result<DateTime> newDateTime(
    year : int,
    month : int,
    day : int,
    hour : int,
    minute : int,
    second : int
)
Result<DateTime> newDateTime(
    year : int,
    month : int,
    day : int,
    hour : int,
    minute : int,
    second : int,
    millisecond : int
)
Result<DateTime> newDateTime(
    year : int,
    month : int,
    day : int,
    hour : int,
    minute : int,
    second : int,
    millisecond : int,
    offset : int
)
```

Bir tarih ve saat.

**Parametreler**

- **year** (`int`): 1-9999
- **month** (`int`): 1-12
- **day** (`int`): o ayda var olan bir gün
- **hour** (`int`): 0-23
- **minute** (`int`): 0-59
- **second** (`int`): 0-59
- **millisecond** (`int`): 0-999; varsayılan 0
- **offset** (`int`): UTC'nin doğusuna dakika, iki yönde en çok 23:59; varsayılan 0

**Hatalar**: Gün yoktur ya da bir sayı aralık dışıdır.

**Hata tipi**: `InvalidArgument`.

### DateTime

```saqut signature
struct DateTime {
    year : int;
    month : int;
    day : int;
    hour : int;
    minute : int;
    second : int;
    millisecond : int;
    offset : int;
}
```

UTC'den sabit bir `offset` uzaktaki saatin gösterdiği tarih ve saat. Elle kurduğunuz ya da değiştirdiğiniz değerde aralık dışı sayı bir üst birime taşar (13. ay, sonraki yılın ocak ayıdır).

**Alanlar**

- **year** (`int`): yıl
- **month** (`int`): 1-12
- **day** (`int`): ayın günü
- **hour** (`int`): 0-23
- **minute** (`int`): 0-59
- **second** (`int`): 0-59
- **millisecond** (`int`): 0-999
- **offset** (`int`): UTC'nin doğusuna dakika; `+03:00`, 180'dir

#### DateTime.toMillis

```saqut signature
long toMillis()
```

Anı 1970 UTC'den beri milisaniye olarak verir.

#### DateTime.weekday

```saqut signature
Weekday weekday()
```

Haftanın günü, bir [`Weekday`](/tr/time/#weekday).

#### DateTime.dayOfYear

```saqut signature
int dayOfYear()
```

Yılın kaçıncı günü, 1-366.

#### DateTime.addMillis

```saqut signature
DateTime addMillis(millis : long)
```

O kadar milisaniye sonrasını yeni değer olarak verir; negatif geri gider. Bütün `add` metotları gibi offset'i korur.

**Parametreler**

- **millis** (`long`): eklenecek milisaniye

#### DateTime.addDays

```saqut signature
DateTime addDays(days : int)
```

24 saatlik günler kadar sonrası.

**Parametreler**

- **days** (`int`): eklenecek gün

#### DateTime.addMonths

```saqut signature
DateTime addMonths(months : int)
```

`months` ay sonraki aynı gün ve saat. Yeni ayda o gün yoksa ayın son günü olur: 31 Ocak artı bir ay, 28 ya da 29 Şubat'tır.

**Parametreler**

- **months** (`int`): eklenecek ay

#### DateTime.addYears

```saqut signature
DateTime addYears(years : int)
```

Yıllar sonraki aynı gün ve saat; 29 Şubat artı bir yıl, 28 Şubat'tır.

**Parametreler**

- **years** (`int`): eklenecek yıl

#### DateTime.startOfDay

```saqut signature
DateTime startOfDay()
```

Aynı günün 00:00'ı, aynı offset'te.

#### DateTime.format

```saqut signature
string format(pattern : string)
string format(
    pattern : string,
    names : DateNames
)
```

Değeri bir kalıba göre metin yapar; harfler [Tarihi metin olarak yazma](/tr/time/#tarihi-metin-olarak-yazma) bölümünde.

**Parametreler**

- **pattern** (`string`): örneğin `yyyy-MM-dd`
- **names** (`DateNames`): ay ve gün için başka adlar; varsayılan İngilizce

#### DateTime.toIsoString

```saqut signature
string toIsoString()
```

`2026-12-25T13:04:05.000+03:00` biçimi (RFC 3339), UTC için `Z`.

#### DateTime.toString

```saqut signature
string toString()
```

[`DateTime.toIsoString`](/tr/time/#datetimetoisostring) ile aynı metin; `print(date)` bunu yazar.

#### DateTime.toHttpDate

```saqut signature
string toHttpDate()
```

Web başlıklarındaki biçim, her zaman GMT: `Sun, 06 Nov 1994 08:49:37 GMT`.

#### DateTime.toLocal

```saqut signature
DateTime toLocal()
```

Aynı anı bilgisayarın diliminde gösterir.

#### DateTime.toUtc

```saqut signature
DateTime toUtc()
```

Aynı an, UTC olarak.

#### DateTime.withLocalOffset

```saqut signature
DateTime withLocalOffset()
```

Tarih ve saat okumasını korur, onu yerel saat sayar. Saatin atladığı bir an boşluk kadar ileri gider; iki kez görünen saatte öncekisi alınır.

### parseIsoDate

```saqut signature
Result<DateTime> parseIsoDate(text : string)
```

`2026-12-25T13:04:05.5+03:00` biçimini ya da yalnız tarihi (UTC gece yarısı) okur. Saat yazılmışsa saniye ve offset gerekir.

**Parametreler**

- **text** (`string`): okunacak metin

**Hatalar**: Metin başka biçimdedir ya da olmayan bir tarih verir. İleti yerini söyler.

**Hata tipi**: `InvalidData`.

### nowMillis

```saqut signature
long nowMillis()
```

Duvar saati: 1970-01-01 UTC'den beri geçen milisaniye. Saat ayarlanınca sıçrayabilir.

### monotonicNanos

```saqut signature
long monotonicNanos()
```

Süre ölçmek için saat, nanosaniye cinsinden. Geri gitmez.

### Weekday

```saqut signature
enum Weekday {
    Monday,
    Tuesday,
    Wednesday,
    Thursday,
    Friday,
    Saturday,
    Sunday
}
```

Haftanın günleri; `Monday as int` 0'dır.

**Değerler**

- **Monday**: birinci gün
- **Tuesday**: ikinci gün
- **Wednesday**: üçüncü gün
- **Thursday**: dördüncü gün
- **Friday**: beşinci gün
- **Saturday**: altıncı gün
- **Sunday**: yedinci gün

### fromMillis

```saqut signature
DateTime fromMillis(millis : long)
DateTime fromMillis(
    millis : long,
    offset : int
)
```

1970'ten `millis` milisaniye sonraki an; UTC olarak ya da `offset` dakika doğudaki saatin gösterdiği gibi.

**Parametreler**

- **millis** (`long`): 1970'ten beri milisaniye
- **offset** (`int`): UTC'nin doğusuna dakika; varsayılan 0

### isLeapYear

```saqut signature
bool isLeapYear(year : int)
```

Yılda 29 Şubat olup olmadığını söyler.

**Parametreler**

- **year** (`int`): yıl

### daysInMonth

```saqut signature
int daysInMonth(year : int, month : int)
```

Ayın gün sayısı, 28-31.

**Parametreler**

- **year** (`int`): yıl
- **month** (`int`): ay

### differenceMillis

```saqut signature
long differenceMillis(
    a : DateTime,
    b : DateTime
)
```

Milisaniye cinsinden `a - b`; `a` sonraysa pozitif.

**Parametreler**

- **a** (`DateTime`): birinci an
- **b** (`DateTime`): ikinci an

### differenceDays

```saqut signature
long differenceDays(
    a : DateTime,
    b : DateTime
)
```

`a - b` içindeki tam 24 saatlik süre sayısı, sıfıra doğru yuvarlanır. Takvim günü için ikisinin [`DateTime.startOfDay`](/tr/time/#datetimestartofday) değerini karşılaştırın.

**Parametreler**

- **a** (`DateTime`): birinci an
- **b** (`DateTime`): ikinci an

### compare

```saqut signature
int compare(a : DateTime, b : DateTime)
```

-1, 0 ya da 1: `a`, `b`'den önce, aynı an ya da sonradır. Offset önemsizdir.

**Parametreler**

- **a** (`DateTime`): birinci an
- **b** (`DateTime`): ikinci an

### DateNames

```saqut signature
struct DateNames {
    months : string[];
    shortMonths : string[];
    weekdays : string[];
    shortWeekdays : string[];
    dayPeriods : string[];
}
```

Kalıbın yazdığı ve okuduğu adlar.

**Alanlar**

- **months** (`string[]`): 12 ay adı (`MMMM`)
- **shortMonths** (`string[]`): 12 kısa ad (`MMM`)
- **weekdays** (`string[]`): pazartesiden başlayan 7 gün adı (`EEEE`)
- **shortWeekdays** (`string[]`): 7 kısa ad (`EEE`)
- **dayPeriods** (`string[]`): günün iki yarısı (`a`)

**Hatalar**: Kısa bir liste, eksik ad gerektiğinde panik verir.

### englishDateNames

```saqut signature
DateNames englishDateNames()
```

İngilizce adlar; olduğu gibi ya da değiştirerek kullanılır.

### parseHttpDate

```saqut signature
Result<DateTime> parseHttpDate(
    text : string
)
```

Web başlığındaki tarihi, iki eski biçimiyle birlikte okur.

**Parametreler**

- **text** (`string`): okunacak metin

**Hatalar**: Metin böyle bir tarih değildir ya da gün adı tarihe uymaz.

**Hata tipi**: `InvalidData`.

### parseDateTime

```saqut signature
Result<DateTime> parseDateTime(
    text : string,
    pattern : string
)
Result<DateTime> parseDateTime(
    text : string,
    pattern : string,
    names : DateNames
)
```

[`DateTime.format`](/tr/time/#datetimeformat) kalıbıyla yazılmış metni okur; metnin tamamı uymalıdır. Kalıpta olmayan parçalar 1970-01-01 00:00 UTC'den alınır.

**Parametreler**

- **text** (`string`): okunacak metin
- **pattern** (`string`): metnin biçimi
- **names** (`DateNames`): başka adlar; varsayılan İngilizce

**Hatalar**: Metin uymuyor, tarih yok, parçalar çelişiyor, kalıptaki tırnak kapanmamış ya da `h` `a` olmadan kullanılmış.

**Hata tipi**: Kapanmamış tırnaklı ya da `a` olmadan `h` içeren kalıp için `InvalidArgument`; metin yanlışsa `InvalidData`.

### localOffset

```saqut signature
int localOffset(millis : long)
```

Bilgisayarın diliminin o andaki offset'i, dakika olarak.

**Parametreler**

- **millis** (`long`): 1970'ten beri milisaniye

### zoneOffset

```saqut signature
Result<int> zoneOffset(
    name : string,
    millis : long
)
```

Adı verilen dilimin o andaki offset'i, dakika olarak.

**Parametreler**

- **name** (`string`): `Europe/Istanbul` gibi bir dilim
- **millis** (`long`): 1970'ten beri milisaniye

**Hatalar**: Böyle bir dilim yoktur ya da adda `..` vardır veya `/` ile başlar.

**Hata tipi**: Bilinmeyen dilim için `NotFound`, `..` içeren ya da `/` ile başlayan ad için `InvalidArgument`, bozuk dilim dosyası için `InvalidData`.

### formatDuration

```saqut signature
string formatDuration(millis : long)
```

İnsan için süre metni: `345ms`, `2m 03s`, `1h 02m 03s`. Bir dakikadan sonra milisaniye yazılmaz.

**Parametreler**

- **millis** (`long`): süre, milisaniye olarak

## İki saat

**Duvar saati** saatin kaç olduğunu söyler ve değiştirilebilir, örneğin bilgisayarın saati düzeltildiğinde. **Tekdüze** (monotonic) saat hiç geri gitmez; bir işin ne kadar sürdüğünü ölçmek için onu iki kez okuyup farkını alın.

```saqut title="use.sqt"
import { nowMillis, monotonicNanos } from "time";

int main() {
    let start : long = monotonicNanos();
    let total : long = 0;
    for (let i = 0; i < 1000; i += 1) {
        total += i as long;
    }
    let elapsed : long = monotonicNanos() - start;
    print(total.toString());
    print((elapsed >= 0).toString());

    let now : long = nowMillis();
    print((now > 1700000000000).toString());
    return 0;
}
```

```text output
499500
true
true
```

Sürelerin kendisi her çalıştırmada farklıdır.

## Tarihler

```saqut title="date.sqt"
import { newDate, newDateTime, DateTime, Weekday } from "time";

Result<void> work() {
    let day : DateTime = newDate(2026, 12, 25)?;
    print(day.year);
    print(day.month);
    print(day.day);
    print(day.weekday() == Weekday.Friday);
    print(day.dayOfYear());
    let meeting : DateTime = newDateTime(2026, 12, 25, 13, 30, 0)?;
    print(meeting.toString());
    let precise : DateTime = newDateTime(2026, 12, 25, 13, 30, 5, 250)?;
    print(precise.toIsoString());
    let abroad : DateTime = newDateTime(2026, 12, 25, 13, 30, 0, 0, 180)?;
    print(abroad.toIsoString());
    newDate(2026, 2, 30)?;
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
2026
12
25
true
359
2026-12-25T13:30:00.000Z
2026-12-25T13:30:05.250Z
2026-12-25T13:30:00.000+03:00
expected a day from 1 to 28 for month 2 of 2026, found 30
```

## Tarihi metin olarak yazma

Kalıpta aynı harfin art arda yazılışı tarihin bir parçasını temsil eder:

| Harfler | Parça |
|---|---|
| `yyyy`, `yy` | yıl, son iki rakam |
| `M`, `MM`, `MMM`, `MMMM` | ay: sayı, kısa ad, ad |
| `d`, `dd` | ayın günü |
| `EEE`, `EEEE` | haftanın günü |
| `H`, `HH` / `h`, `hh` | 0 ile 23 / 1 ile 12 arası saat |
| `m`, `mm`, `s`, `ss`, `SSS` | dakika, saniye, milisaniye |
| `a` | AM ya da PM |
| `XXX` | `+03:00` gibi fark, UTC için `Z` |

Tek tırnak arasındaki metin olduğu gibi yazılır; `''` tek bir tırnaktır.

```saqut title="format.sqt"
import { newDateTime, englishDateNames, DateTime, DateNames } from "time";

Result<void> work() {
    let when : DateTime = newDateTime(2026, 3, 5, 14, 7, 9)?;
    print(when.format("dd.MM.yyyy HH:mm:ss"));
    print(when.format("d MMMM yyyy, EEEE"));
    print(when.format("EEE d MMM yy"));
    print(when.format("h:mm a 'o''clock' XXX"));

    let names : DateNames = englishDateNames();
    names.months[2] = "Mart";
    print(when.format("d MMMM", names));
    print(when.toHttpDate());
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
05.03.2026 14:07:09
5 March 2026, Thursday
Thu 5 Mar 26
2:07 PM o'clock Z
5 Mart
Thu, 05 Mar 2026 14:07:09 GMT
```

## Metinden tarih okuma

```saqut title="parse.sqt"
import { parseIsoDate, parseHttpDate, parseDateTime, englishDateNames, DateTime } from "time";

Result<void> work() {
    let iso : DateTime = parseIsoDate("2026-12-25T13:04:05+03:00")?;
    print(iso.hour);
    print(iso.offset);
    print(parseIsoDate("2026-12-25")?.toString());
    print(parseHttpDate("Sun, 06 Nov 1994 08:49:37 GMT")?.toString());
    print(parseDateTime("05.03.2026 14:07", "dd.MM.yyyy HH:mm")?.toString());
    print(parseDateTime("5 March 2026", "d MMMM yyyy", englishDateNames())?.toString());
    parseIsoDate("25/12/2026")?;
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
13
180
2026-12-25T00:00:00.000Z
1994-11-06T08:49:37.000Z
2026-03-05T14:07:00.000Z
2026-03-05T00:00:00.000Z
parseIsoDate: line 1, column 3: expected a digit, found `/`
```

## Hesaplama

```saqut title="math.sqt"
import { newDate, compare, differenceMillis, differenceDays, isLeapYear, daysInMonth, formatDuration, DateTime } from "time";

Result<void> work() {
    let start : DateTime = newDate(2026, 1, 31)?;
    print(start.addMonths(1).toString());
    print(start.addDays(1).toString());
    print(start.addYears(1).toString());
    print(start.addMillis(90000).toString());
    print(start.addMillis(90000).startOfDay().toString());

    let end : DateTime = newDate(2026, 3, 1)?;
    print(differenceDays(end, start).toString());
    print(differenceMillis(end, start).toString());
    print(compare(start, end));
    print(isLeapYear(2028).toString());
    print(daysInMonth(2028, 2));
    print(formatDuration(345));
    print(formatDuration(3723000));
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
2026-02-28T00:00:00.000Z
2026-02-01T00:00:00.000Z
2027-01-31T00:00:00.000Z
2026-01-31T00:01:30.000Z
2026-01-31T00:00:00.000Z
29
2505600000
-1
true
29
345ms
1h 02m 03s
```

## Saat dilimleri

Dilimler `/usr/share/zoneinfo` altındaki dosyalardan gelir ve `TZ` değişkenine uyar.

```saqut title="zone.sqt"
import { fromMillis, newDateTime, zoneOffset, DateTime } from "time";

Result<void> work() {
    print(fromMillis(0).toString());
    print(fromMillis(0, 180).toString());
    let noon : DateTime = newDateTime(2026, 7, 1, 12, 0, 0)?;
    print(noon.toMillis().toString());
    let offset : int = zoneOffset("Europe/Istanbul", noon.toMillis())?;
    print(offset);
    print(fromMillis(noon.toMillis(), offset).toString());
    zoneOffset("Mars/Base", 0)?;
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
1970-01-01T00:00:00.000Z
1970-01-01T03:00:00.000+03:00
1782907200000
180
2026-07-01T15:00:00.000+03:00
zoneOffset "Mars/Base": unknown time zone
```

Bilgisayarın kendi dilimi için:

`now`, `utcNow` ve öteki işlevler import edilir; `toLocal`, `toUtc` ve `withLocalOffset` `DateTime`'ın üyeleridir, bir değer üzerinde çağrılır.

```saqut title="now.sqt"
import { now, utcNow, localOffset, nowMillis, DateTime } from "time";

int main() {
    let here : DateTime = now();
    let world : DateTime = utcNow();
    print((world.offset == 0).toString());
    print((here.offset == localOffset(nowMillis())).toString());
    print((world.toLocal().offset == here.offset).toString());
    print((here.toUtc().offset == 0).toString());
    print((here.withLocalOffset().hour == here.hour).toString());
    return 0;
}
```

```text output
true
true
true
true
true
```

Depodaki `examples/calendar.sqt` bir ayın takvimini yazar.

## Alıştırma

25 Aralık 2026'dan 1 Ocak 2027'ye kaç gün var?

<details>
<summary>Cevap</summary>

```saqut title="ans.sqt"
import { newDate, differenceDays, DateTime } from "time";

int main() {
    let start : DateTime = newDate(2026, 12, 25) catch e {
        print(e.message);
        return 1;
    };
    let end : DateTime = newDate(2027, 1, 1) catch e {
        print(e.message);
        return 1;
    };
    print(differenceDays(end, start).toString());
    return 0;
}
```

```text output
7
```

</details>
