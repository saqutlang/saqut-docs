---
title: "time"
description: "Saatler, tarihler, tarih metinleri, saat dilimleri ve süreler."
---

`time` modülünde iki saat, bir tarih tipi, metin biçimleri ve saat dilimleri vardır.

## İki saat

- `long nowMillis()`<br />duvar saati: 1970 yılının başından (UTC) bu yana geçen milisaniye
- `long monotonicNanos()`<br />süre ölçmek için saat, nanosaniye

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

`DateTime`, bir tarih ve günün saatidir. Alanları `year`, `month`, `day`, `hour`, `minute`, `second`, `millisecond` ve `offset`'tir. **offset**, saatin UTC'den dakika cinsinden farkıdır; doğu artıdır, yani `180` `+03:00` demektir. **UTC**, dünyanın ortak referans saatidir.

- `Result<DateTime> newDate(year, month, day)`<br />UTC gece yarısı; var olmayan bir gün ya da 1 ile 9999 dışında bir yıl hata verir
- `Result<DateTime> newDateTime(year, month, day, hour, minute, second)`
- `Result<DateTime> newDateTime(..., second, millisecond)`
- `Result<DateTime> newDateTime(..., second, millisecond, offset)`
- `Weekday weekday()`<br />`Monday` ile `Sunday` arası; `Monday as int` 0'dır
- `int dayOfYear()`<br />1 ile 366 arası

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

Bir tarihi `print` etmek, `toString()` ve `toIsoString()` aynı metni verir.

## Tarihi metin olarak yazma

- `string format(pattern : string)`
- `string format(pattern : string, names : DateNames)`<br />ay ve gün adları başka
- `DateNames englishDateNames()`
- `string toIsoString()`, `string toString()`<br />`2026-12-25T13:04:05.000+03:00` biçimi (RFC 3339, ISO 8601)
- `string toHttpDate()`<br />web başlıklarında kullanılan biçim, hep GMT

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

`DateNames` ayları, pazartesiden başlayan günleri ve günün iki yarısını tutar; başka bir dilin adlarıyla değiştirebilirsiniz.

## Metinden tarih okuma

- `Result<DateTime> parseIsoDate(text : string)`<br />`2026-12-25T13:04:05+03:00` ya da yalnız tarih (UTC gece yarısı)
- `Result<DateTime> parseHttpDate(text : string)`<br />web başlığındaki tarih
- `Result<DateTime> parseDateTime(text : string, pattern : string)`<br />kalıp `format`'ınkiyle aynıdır; metnin tamamı uymalıdır
- `Result<DateTime> parseDateTime(text : string, pattern : string, names : DateNames)`

Kalıpta olmayan parçalar 1970-01-01 00:00 UTC'den alınır.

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

- `addMillis(n)`, `addDays(n)`, `addMonths(n)`, `addYears(n)`<br />yeni bir `DateTime`; 31 Ocak artı bir ay 28 ya da 29 Şubat olur
- `startOfDay()`<br />aynı günün 00:00'ı
- `long toMillis()`<br />anın 1970'ten beri milisaniyesi
- `long differenceMillis(a, b)`, `long differenceDays(a, b)`<br />`a - b`
- `int compare(a, b)`<br />-1, 0 ya da 1; farklar (offset) önemsizdir
- `bool isLeapYear(year)`, `int daysInMonth(year, month)`
- `string formatDuration(millis)`<br />insanlar için süre: `345ms`, `2m 03s`, `1h 02m 03s`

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

- `DateTime fromMillis(millis)`<br />o an, UTC olarak
- `DateTime fromMillis(millis, offset)`<br />o an, `offset` dakika doğudaki bir saatin gösterdiği gibi
- `Result<int> zoneOffset(name : string, millis : long)`<br />`Europe/Istanbul` gibi adı olan bir dilimin o andaki farkı
- `int localOffset(millis : long)`<br />bilgisayarın diliminin farkı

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
zoneOffset "Mars/Base": readFile "/usr/share/zoneinfo/Mars/Base": No such file or directory
```

Bilgisayarın kendi dilimi için:

- `DateTime now()`, `DateTime utcNow()`<br />şu an, yerel ya da UTC
- `toLocal()`, `toUtc()`<br />aynı an, öteki dilimde gösterilmiş hali
- `withLocalOffset()`<br />tarih ve saat okumasını tutar ve onu yerel saat sayar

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
