---
title: "csv"
description: "Virgülle ayrılmış metin olarak tutulan tabloları okumak ve yazmak."
tableOfContents:
  maxHeadingLevel: 4
---

**CSV** (virgülle ayrılmış değerler), tablolar için basit bir metin biçimidir: her satır bir kayıt, değerlerin arasında virgül. Hesap tablosu programları bu biçimde kaydedip açabilir. `csv` modülü onu okur ve yazar.

## Başvuru

Adlar `"csv"`'den import ister; metotlar istemez. Her değer metindir: tip tahmini yapılmaz.

**Hata tipleri**: her giriş [hatasının](/tr/errors/) `type` değerini söyler.

### parseCsv

```saqut signature
Result<Csv> parseCsv(text : string)
Result<Csv> parseCsv(
    text : string,
    separator : string
)
```

İlk satırı sütun adları olan tabloyu okur. Tırnaklı değer ayırıcı, satır sonu ve ikilenmiş tırnak (`""`) içerebilir.

**Parametreler**

- **text** (`string`): CSV metni
- **separator** (`string`): `"` ve satır sonu dışında tek bir ASCII karakter; varsayılan `,`

**Hatalar**: Metin boş ya da bozuktur, satır uzunlukları farklıdır ya da sütun adı boş veya yinelenmiştir. İleti satır ve sütunu söyler. İzin verilmeyen ayırıcı da hatadır.

**Hata tipi**: Hatalı metin için `InvalidData`, hatalı ayırıcı için `InvalidArgument`.

### Csv

```saqut signature
struct Csv {
    header : CsvHeader;
    records : CsvRow[];
}
```

Bir tablo: sütun adları ve satırlar.

**Alanlar**

- **header** (`CsvHeader`): modülün kendi alanı; değiştirmeyin
- **records** (`CsvRow[]`): modülün kendi alanı; değiştirmeyin

#### Csv.names

```saqut signature
string[] names()
```

Sütun adları, sırayla.

#### Csv.rows

```saqut signature
CsvRow[] rows()
```

Ad satırı dışındaki satırlar.

#### Csv.toString

```saqut signature
string toString()
```

Tabloyu metin yapar: değerler arasında `,`, her satırdan sonra CRLF (görünmeyen iki karakter). Değer yalnız gerektiğinde tırnaklanır.

### CsvRow

```saqut signature
struct CsvRow {
    header : CsvHeader;
    fields : string[];
}
```

Bir satır: her sütun için bir değer.

**Alanlar**

- **header** (`CsvHeader`): modülün kendi alanı; değiştirmeyin
- **fields** (`string[]`): modülün kendi alanı; değiştirmeyin

#### CsvRow.get

```saqut signature
Result<string> get(name : string)
```

Bu adlı sütundaki değer.

**Parametreler**

- **name** (`string`): sütun adı

**Hatalar**: Böyle bir sütun yoktur.

**Hata tipi**: `NotFound`.

#### CsvRow.has

```saqut signature
bool has(name : string)
```

Bu adlı sütun olup olmadığını söyler.

**Parametreler**

- **name** (`string`): sütun adı

#### CsvRow.values

```saqut signature
string[] values()
```

Satırın bütün değerleri, sütun sırasıyla.

### parseCsvRecords

```saqut signature
Result<string[][]> parseCsvRecords(
    text : string
)
Result<string[][]> parseCsvRecords(
    text : string,
    separator : string
)
```

Ad satırı olmayan metni okur; her satır bir kayıttır. Bütün satırlar ilki kadar alan içermelidir.

**Parametreler**

- **text** (`string`): CSV metni
- **separator** (`string`): `"` ve satır sonu dışında tek bir ASCII karakter; varsayılan `,`

**Hatalar**: Metin boş ya da bozuktur veya satır uzunlukları farklıdır.

**Hata tipi**: Hatalı metin için `InvalidData`, hatalı ayırıcı için `InvalidArgument`.

### newCsv

```saqut signature
Result<Csv> newCsv(
    names : string[],
    rows : string[][]
)
```

Sütun adları ve satırlardan tablo kurar; [`Csv.toString`](/tr/csv/#csvtostring) ile yazılır.

**Parametreler**

- **names** (`string[]`): sütun adları
- **rows** (`string[][]`): değer satırları

**Hatalar**: Sütun yoktur, ad boş ya da yinelenmiştir veya bir satırın değer sayısı farklıdır.

**Hata tipi**: `InvalidArgument`.

## İlk örnek

```saqut title="first.sqt"
import { parseCsv, Csv, CsvRow } from "csv";

Result<void> work() {
    let table : Csv = parseCsv("name,city\nAda,London\nKim,Izmir\n")?;
    for (const row : CsvRow in table.rows()) {
        print(row.get("name")? + " lives in " + row.get("city")?);
    }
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
Ada lives in London
Kim lives in Izmir
```

İlk satır sütun adlarını tutar. `rows` diğer satırları verir, `get` değeri sütun adıyla bulur.

## Okuma

```saqut title="row.sqt"
import { parseCsv, Csv, CsvRow } from "csv";

Result<void> work() {
    let table : Csv = parseCsv("name;note\n\"Turing; Alan\";\"said \"\"hi\"\"\"\n", ";")?;
    print(table.names().join(" | "));
    let row : CsvRow = table.rows()[0];
    print(row.values().join(" | "));
    print(row.has("note").toString());
    print(row.has("age").toString());
    print(row.get("age") ?? "no such column");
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
name | note
Turing; Alan | said "hi"
true
false
no such column
```

```saqut title="records.sqt"
import { parseCsvRecords } from "csv";

Result<void> work() {
    let lines : string[][] = parseCsvRecords("1,2\n3,4\n")?;
    print(lines.length);
    print(lines[1][0]);
    let tabbed : string[][] = parseCsvRecords("a\tb\n", "\t")?;
    print(tabbed[0].join(" + "));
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
2
3
a + b
```

## Yazma

```saqut title="write.sqt"
import { newCsv, Csv } from "csv";

Result<void> work() {
    let rows : string[][] = [["pen", "2"], ["paper, A4", "5"]];
    let table : Csv = newCsv(["item", "count"], rows)?;
    print(table.toString());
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
item,count
pen,2
"paper, A4",5

```

## Metin yanlışsa

Okuma katıdır. Hata satırı ve sütunu söyler.

```saqut title="bad.sqt"
import { parseCsv, newCsv, Csv } from "csv";

void show(text : string) {
    let table : Csv = parseCsv(text) catch e {
        print(e.message);
        return;
    };
    print(table.rows().length);
}

int main() {
    show("a,b\n1\n");
    show("a,a\n");
    show("");
    let made : Result<Csv> = newCsv(["a"], [["1", "2"]]);
    let none : Csv = made catch e {
        print(e.message);
        return 0;
    };
    return 0;
}
```

```text output
line 2, column 1: expected 2 fields as in the first line, found 1
line 1, column 3: expected a new column name, found "a" a second time
line 1, column 1: expected a line of column names, found the end of the text
newCsv: row 1 has a length of 2, the number of columns is 1
```

## Alıştırma

Bir tablonun `count` sütununu toplayın.

<details>
<summary>Cevap</summary>

```saqut title="ans.sqt"
import { parseCsv, Csv, CsvRow } from "csv";

Result<int> total(text : string) {
    let table : Csv = parseCsv(text)?;
    let sum : int = 0;
    for (const row : CsvRow in table.rows()) {
        sum += int.parse(row.get("count")?)?;
    }
    return sum;
}

int main() {
    print(total("item,count\npen,2\npaper,5\n") ?? -1);
    return 0;
}
```

```text output
7
```

</details>
