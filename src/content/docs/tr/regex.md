---
title: "regex"
description: "Düzenli ifadelerle metinde aramak, değiştirmek ve metni bölmek."
---

**Düzenli ifade**, bir kalıbı anlatan kısa bir metindir; örneğin "bir ya da daha çok rakam". `regex` modülü böyle kalıplarla metinde arar, değiştirir ve metni böler.

```saqut title="first.sqt"
import { compileRegex, Regex, Match } from "regex";

Result<void> work() {
    let number : Regex = compileRegex("[0-9]+")?;
    print(number.matches("room 12").toString());
    let found : Match = number.find("room 12, floor 3") else {
        print("no match");
        return;
    };
    print(found.text);
    print(found.start);
    print(found.end);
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
true
12
5
7
```

`compileRegex` kalıbı bir kez `Regex`'e çevirir, sonra onu istediğiniz kadar kullanırsınız. Kalıp yanlış olabileceği için [`Result`](/tr/errors/) döndürür. `[0-9]+` bir ya da daha çok rakam demektir.

## Kalıp

Kalıbın anlamı Python'un `re` modülündekiyle aynıdır. En çok kullanılan parçalar:

| Parça | Anlamı |
|---|---|
| `.` | satır sonu dışında herhangi bir karakter |
| `[abc]`, `[a-z]` | bunlardan biri |
| `\d`, `\w`, `\s` | bir rakam; harf, rakam ya da `_`; boşluk |
| `*`, `+`, `?` | önündeki parçadan sıfır ya da daha çok, bir ya da daha çok, sıfır ya da bir |
| `{3}` | tam üç tane |
| `^`, `$` | metnin başı ve sonu |
| `a\|b` | `a` ya da `b` |
| `(...)` | **grup**, eşleşmenin ayrıca alabileceğiniz bir bölümü |
| `(?P<ad>...)` | adı olan grup |

saQut [metninde](/tr/strings/) ters eğik çizgi iki kez, `{` ve `}` de iki kez yazılır.

Geri başvuru (`\1`) ve ileri/geri bakış (`(?=...)`) yoktur. Buna karşılık bir aramanın süresi, kalıbın ve metnin boyutuna göre her zaman sınırlıdır.

## Regex yapmak

- `Result<Regex> compileRegex(pattern : string)`
- `Result<Regex> compileRegex(pattern : string, flags : string)`

Bayraklar harftir: `i` büyük küçük harf ayrımını kaldırır, `m` `^` ve `$`'ın her satırda çalışmasını sağlar, `s` `.`'nın satır sonunu da eşlemesine izin verir.

`Regex` düz bir değerdir; bir iş parçacığı kendi kopyasını alır.

```saqut title="flags.sqt"
import { compileRegex, Regex } from "regex";

Result<void> work() {
    print(compileRegex("cat")?.matches("CAT").toString());
    print(compileRegex("cat", "i")?.matches("CAT").toString());
    print(compileRegex("^b$")?.matches("a\nb").toString());
    print(compileRegex("^b$", "m")?.matches("a\nb").toString());
    print(compileRegex("a.b")?.matches("a\nb").toString());
    print(compileRegex("a.b", "s")?.matches("a\nb").toString());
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
false
true
false
true
false
true
```

## Arama

- `bool matches(text : string)`<br />kalıp metnin herhangi bir yerinde var mı; bütün metni sormak için `^` ve `$` yazın
- `opt<Match> find(text : string)`<br />ilk eşleşme ya da `null`
- `Match[] findAll(text : string)`<br />soldan sağa, üst üste binmeyen bütün eşleşmeler

`Match` alanları:

- `text : string`<br />eşleşen metin
- `start : int`, `end : int`<br />`slice`'ın saydığı gibi harf cinsinden konumlar
- `groups : opt<string>[]`<br />gruplar; `groups[0]` ilk gruptur; eşleşmeye katılmayan grup `null`'dır
- `names : string[]`<br />her grubun adı, adı yoksa boş

ve bir üyesi:

- `opt<string> group(name : string)`<br />bu adlı grup ya da `null`

```saqut title="groups.sqt"
import { compileRegex, Regex, Match } from "regex";

Result<void> work() {
    // in a saQut string a backslash is written twice
    let date : Regex = compileRegex("(?P<year>\\d{{4}})-(\\d\\d)(-\\d\\d)?")?;
    let found : Match = date.find("due 2026-12") else {
        return;
    };
    print(found.text);
    print(found.groups[0] ?? "-");
    print(found.groups[1] ?? "-");
    print(found.groups[2] ?? "-");
    print(found.names[0]);
    print(found.group("year") ?? "-");
    print(found.group("month") ?? "-");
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
2026-12
2026
12
-
year
2026
-
```

## Değiştirme ve bölme

- `string replace(text : string, replacement : string)`<br />her eşleşme değiştirilir
- `string[] split(text : string)`<br />eşleşmeler arasındaki parçalar

Yeni metinde `$1` ilk grup, `$0` bütün eşleşme, `$ad` ya da `${ad}` adlı grup, `$$` ise bir dolar işaretidir. `split` kalıbında grup varsa grupların metni parçaların arasına konur.

```saqut title="all.sqt"
import { compileRegex, Regex, Match } from "regex";

Result<void> work() {
    let word : Regex = compileRegex("[a-z]+")?;
    for (const found : Match in word.findAll("one, two, 3")) {
        print(found.text);
    }
    let pair : Regex = compileRegex("(\\w+)=(\\w+)")?;
    print(pair.replace("a=1 b=2", "$2:$1"));
    let comma : Regex = compileRegex("\\s*,\\s*")?;
    print(comma.split("x , y,z").toString());
    let kept : Regex = compileRegex("([+-])")?;
    print(kept.split("1+2-3").toString());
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
one
two
1:a 2:b
["x", "y", "z"]
["1", "+", "2", "-", "3"]
```

## Yanlış kalıplar

```saqut title="bad.sqt"
import { compileRegex, Regex } from "regex";

void show(pattern : string) {
    let regex : Regex = compileRegex(pattern) catch e {
        print(e.message);
        return;
    };
    print("fine");
}

int main() {
    show("(abc");
    show("(a)\\1");
    show("a(?=b)");
    return 0;
}
```

```text output
invalid pattern at column 1: missing ')'
invalid pattern at column 4: back references are not supported
invalid pattern at column 2: look ahead and look behind are not supported
```

Depodaki `examples/grep.sqt`, bir dosyanın ya da standart girdinin eşleşen satırlarını yazan ve [terminalde](/tr/terminal/) eşleşmeleri renklendiren küçük bir arama programıdır.

## Alıştırma

`09:45` gibi bir saati kabul eden, başka hiçbir şeyi kabul etmeyen bir kalıp yazın.

<details>
<summary>Cevap</summary>

```saqut title="ans.sqt"
import { compileRegex, Regex } from "regex";

Result<void> work() {
    let time : Regex = compileRegex("^([01][0-9]|2[0-3]):[0-5][0-9]$")?;
    print(time.matches("09:45").toString());
    print(time.matches("25:00").toString());
    print(time.matches("at 09:45").toString());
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
true
false
false
```

</details>
