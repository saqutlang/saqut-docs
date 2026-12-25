---
title: "csv"
description: "Virgülle ayrılmış metin olarak tutulan tabloları okumak ve yazmak."
---

**CSV** (virgülle ayrılmış değerler), tablolar için basit bir metin biçimidir: her satır bir kayıt, değerlerin arasında virgül. Hesap tablosu programları bu biçimde kaydedip açabilir. `csv` modülü onu okur ve yazar.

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

- `Result<Csv> parseCsv(text : string)`<br />ilk satırı sütun adları olan bir tablo
- `Result<Csv> parseCsv(text : string, separator : string)`<br />aynısı başka bir ayraçla: `"` ve satır sonu dışında tek bir ASCII karakter
- `Result<string[][]> parseCsvRecords(text : string)`<br />ad satırı olmayan metin; her satır bir kayıttır
- `Result<string[][]> parseCsvRecords(text : string, separator : string)`<br />aynısı başka bir ayraçla

Tırnak içindeki bir değer ayracı, satır sonlarını ve iki kez yazılmış tırnakları (`""`) taşıyabilir. Her değer metindir; tip tahmini yapılmaz, gerekirse [`int.parse`](/tr/errors/) gibi işlevlerle dönüştürün.

`Csv` üzerinde:

- `string[] names()`<br />sütun adları
- `CsvRow[] rows()`<br />ad satırı hariç satırlar

`CsvRow` üzerinde:

- `Result<string> get(name : string)`<br />bu sütundaki değer; öyle bir sütun yoksa hata
- `bool has(name : string)`<br />bu adda sütun var mı
- `string[] values()`<br />sütun sırasıyla bütün değerler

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

- `Result<Csv> newCsv(names : string[], rows : string[][])`<br />sütun adları ve satırlardan bir tablo
- `string toString()`<br />tablonun metni

Bir değer yalnız gerektiğinde tırnak içine alınır. Her satır CR ve LF ile biter; bunlar CSV standardının kullandığı, görünmeyen iki karakterdir.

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
