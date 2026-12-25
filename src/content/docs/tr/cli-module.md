---
title: "cli"
description: "Programınızın komut satırındaki seçenekleri ve argümanları okuyun."
tableOfContents:
  maxHeadingLevel: 4
---

Programın adından sonra yazılan sözcükler, `greet --loud Ada`'daki gibi, onun **komut satırıdır**. `-` ile başlayan sözcük genellikle bir **seçenek** (`--greeting Hi`) ya da değersiz seçenek olan **bayraktır** (`--loud`). Öteki sözcükler **argümandır**. `cli` modülü bunları sizin için okur ve yardım metnini yazar. Bu, kendi programlarınız içindir; `saqut` komutunun kendisi [komut satırı sayfasındadır](/tr/cli/).

## Başvuru

[`newCli`](/tr/cli-module/#newcli) `"cli"`'den import ister; metotlar istemez. Bildirimdeki hataları [`Cli.parse`](/tr/cli-module/#cliparse) bildirir.

**Hata tipleri**: her giriş [hatasının](/tr/errors/) `type` değerini söyler.

### newCli

```saqut signature
Cli newCli(
    name : string,
    description : string
)
```

Bir programın tanımını başlatır.

**Parametreler**

- **name** (`string`): program adı
- **description** (`string`): yardımda görünen satır

### Cli

```saqut signature
struct Cli {
    name : string;
    description : string;
    path : string;
    options : CliOption[];
    arguments : CliArgument[];
    commands : Cli[];
    problems : string[];
}
```

Bir komut ve aldıkları. [`newCli`](/tr/cli-module/#newcli) ile kurulur, metotlarıyla doldurulur.

**Alanlar**

- **name** (`string`): programın ya da alt komutun adı
- **description** (`string`): yardımda görünen satır
- **path** (`string`): modülün kendi alanı; değiştirmeyin
- **options** (`CliOption[]`): modülün kendi alanı; değiştirmeyin
- **arguments** (`CliArgument[]`): modülün kendi alanı; değiştirmeyin
- **commands** (`Cli[]`): modülün kendi alanı; değiştirmeyin
- **problems** (`string[]`): modülün kendi alanı; değiştirmeyin

#### Cli.option

```saqut signature
void option(
    name : string,
    short : string,
    valueName : string,
    help : string
)
```

Değer alan bir seçenek ekler: `--name V`, `--name=V`, `-n V` ya da `-nV`.

**Parametreler**

- **name** (`string`): uzun ad, `--name` olarak yazılır
- **short** (`string`): tek harf ya da `""`
- **valueName** (`string`): yardımda değerin adı
- **help** (`string`): yardımdaki satır

#### Cli.flag

```saqut signature
void flag(
    name : string,
    short : string,
    help : string
)
```

Değersiz bir seçenek ekler; kısalar birleşir, `-vv`.

**Parametreler**

- **name** (`string`): uzun ad, `--name` olarak yazılır
- **short** (`string`): tek harf ya da `""`
- **help** (`string`): yardımdaki satır

#### Cli.argument

```saqut signature
void argument(name : string, help : string)
```

Sıradaki konumlu argümanı ekler; komut satırında olmalıdır.

**Parametreler**

- **name** (`string`): argümanın adı
- **help** (`string`): yardımdaki satır

#### Cli.optionalArgument

```saqut signature
void optionalArgument(
    name : string,
    help : string
)
```

[`Cli.argument`](/tr/cli-module/#cliargument) gibi ama yazılmayabilir.

**Parametreler**

- **name** (`string`): argümanın adı
- **help** (`string`): yardımdaki satır

#### Cli.restArguments

```saqut signature
void restArguments(
    name : string,
    help : string
)
```

Kalan bütün konumlu sözcükleri alır; hiç de olabilir.

**Parametreler**

- **name** (`string`): argümanın adı
- **help** (`string`): yardımdaki satır

#### Cli.command

```saqut signature
Cli command(
    name : string,
    description : string
)
```

Kendi seçenek ve argümanları olan bir alt komut ekler.

**Parametreler**

- **name** (`string`): komut satırındaki sözcük
- **description** (`string`): yardımda görünen satır

**Dönüş**: Üzerine bildirim yapılacak yeni [`Cli`](/tr/cli-module/#cli).

#### Cli.parse

```saqut signature
Result<CliResult> parse(words : string[])
```

Komut satırı sözcüklerini okur; genellikle [`sys`](/tr/sys/) `args()`. `--help` ve `-h` yalnız [`CliResult.wantsHelp`](/tr/cli-module/#cliresultwantshelp) değerini `true` yapar. Yazdırmaz, programı durdurmaz.

**Parametreler**

- **words** (`string[]`): sözcükler

**Hatalar**: Bir sözcük yanlıştır ya da zorunlu argüman eksiktir (ileti adını söyler) ya da bildirimde hata vardır.

**Hata tipi**: `InvalidArgument`.

#### Cli.help

```saqut signature
string help()
```

Bu komutun yardım metni, sondaki satır sonu olmadan.

### CliResult

```saqut signature
struct CliResult {
    root : Cli;
    reached : Cli;
    commandNames : string[];
    declared : string[];
    found : string[];
    restWords : string[];
    optionNames : string[];
    optionValues : string[];
    helpWanted : bool;
}
```

[`Cli.parse`](/tr/cli-module/#cliparse)'ın bulduğu. Alanlardan değil metotlardan sorun.

**Alanlar**

- **root** (`Cli`): modülün kendi alanı; değiştirmeyin
- **reached** (`Cli`): modülün kendi alanı; değiştirmeyin
- **commandNames** (`string[]`): modülün kendi alanı; değiştirmeyin
- **declared** (`string[]`): modülün kendi alanı; değiştirmeyin
- **found** (`string[]`): modülün kendi alanı; değiştirmeyin
- **restWords** (`string[]`): modülün kendi alanı; değiştirmeyin
- **optionNames** (`string[]`): modülün kendi alanı; değiştirmeyin
- **optionValues** (`string[]`): modülün kendi alanı; değiştirmeyin
- **helpWanted** (`bool`): modülün kendi alanı; değiştirmeyin

#### CliResult.option

```saqut signature
opt<string> option(name : string)
```

Seçeneğin değeri; birkaç kez verildiyse sonuncusu; verilmediyse `null`.

**Parametreler**

- **name** (`string`): uzun ad, `--name` olarak yazılır

**Hatalar**: Ad hiç bildirilmediyse panik verir.

#### CliResult.values

```saqut signature
string[] values(name : string)
```

Seçeneğin bütün değerleri, sırayla.

**Parametreler**

- **name** (`string`): uzun ad, `--name` olarak yazılır

**Hatalar**: Ad hiç bildirilmediyse panik verir.

#### CliResult.flag

```saqut signature
bool flag(name : string)
```

Bayrağın ya da seçeneğin verilip verilmediğini söyler.

**Parametreler**

- **name** (`string`): uzun ad, `--name` olarak yazılır

**Hatalar**: Ad hiç bildirilmediyse panik verir.

#### CliResult.count

```saqut signature
int count(name : string)
```

Kaç kez verildiği: `-vvv` için 3.

**Parametreler**

- **name** (`string`): uzun ad, `--name` olarak yazılır

**Hatalar**: Ad hiç bildirilmediyse panik verir.

#### CliResult.argument

```saqut signature
opt<string> argument(name : string)
```

Adıyla konumlu argüman; yazılmadıysa `null`.

**Parametreler**

- **name** (`string`): argümanın adı

**Hatalar**: Ad hiç bildirilmediyse panik verir.

#### CliResult.has

```saqut signature
bool has(name : string)
```

Konumlu argümanın verilip verilmediğini söyler.

**Parametreler**

- **name** (`string`): argümanın adı

**Hatalar**: Ad hiç bildirilmediyse panik verir.

#### CliResult.rest

```saqut signature
string[] rest()
```

[`Cli.restArguments`](/tr/cli-module/#clirestarguments)'ın aldığı sözcükler.

#### CliResult.command

```saqut signature
opt<string> command()
```

Adı geçen alt komut; iç içeyse `"remote add"`; yoksa `null`.

#### CliResult.wantsHelp

```saqut signature
bool wantsHelp()
```

`--help` ya da `-h` verildiyse `true`: [`CliResult.help`](/tr/cli-module/#cliresulthelp) yazdırıp durun.

#### CliResult.help

```saqut signature
string help()
```

Satırda adı geçen komutun yardımı.

## İlk örnek

Programın ne aldığını tarif eder, sonra sözcükleri `parse`'a verirsiniz. Sözcükleri [`args()`](/tr/sys/) verir; programı `saqut run greet.sqt -- --loud Ada` diye çalıştırın.

```saqut title="greet.sqt"
import { newCli, Cli, CliResult } from "cli";
import { args } from "sys";

Result<void> run(words : string[]) {
    let cli : Cli = newCli("greet", "Says hello to people.");
    cli.option("greeting", "g", "WORD", "what to say instead of Hello");
    cli.flag("loud", "l", "in capital letters");
    cli.restArguments("names", "who to greet");

    let given : CliResult = cli.parse(words)?;
    if (given.wantsHelp()) {
        print(given.help());
        return;
    }
    let greeting : string = given.option("greeting") ?? "Hello";
    for (const name : string in given.rest()) {
        let line : string = greeting + ", " + name + "!";
        if (given.flag("loud")) {
            line = line.toUpper();
        }
        print(line);
    }
    return;
}

int main() {
    // a real program passes `args()`; the two calls below show what it gets
    run(["--loud", "-g", "Hi", "Ada", "Grace"]) catch e {
        print(e.message);
    };
    run(["--help"]) catch e {
        print(e.message);
    };
    run(args()) catch e {
        print(e.message);
        return 2;
    };
    return 0;
}
```

```text output
HI, ADA!
HI, GRACE!
Usage: greet [options] [names...]

Says hello to people.

Arguments:
  names  who to greet

Options:
  -g, --greeting WORD  what to say instead of Hello
  -l, --loud           in capital letters
  -h, --help           show this help
```

## Satır satır

- `newCli(name, description)` tarifi başlatır.
- `parse(words)` bir [`Result<CliResult>`](/tr/errors/) döndürür. Hiçbir şey yazdırmaz, programı durdurmaz.
- `--help` ve `-h` yalnız `wantsHelp()`'i true yapar; `help()`'i yazdırıp durun.

## Sözcükler nasıl yazılabilir

`--name value`, `--name=value`, `-n value` ve `-nvalue` aynı anlama gelir. Kısa bayraklar birleştirilebilir: `-vv`. `--` sonrasındaki her sözcük argümandır.

```saqut title="spelling.sqt"
import { newCli, Cli, CliResult } from "cli";

Cli declare() {
    let cli : Cli = newCli("pack", "Packs files.");
    cli.option("output", "o", "FILE", "where to write");
    cli.option("exclude", "x", "PATTERN", "skip these files");
    cli.flag("verbose", "v", "say more; -vv says even more");
    cli.argument("source", "the folder to pack");
    cli.optionalArgument("label", "a name for the archive");
    return cli;
}

Result<void> show(words : string[]) {
    let given : CliResult = declare().parse(words)?;
    print("output   " + (given.option("output") ?? "-"));
    print("exclude  [" + given.values("exclude").join(" ") + "]");
    print("verbose  " + given.count("verbose").toString());
    print("source   " + (given.argument("source") ?? "-"));
    print("label    " + given.has("label").toString());
    return;
}

int main() {
    let lines : string[] = [
        "-vv --output=a.zip -x *.o -x*.log photos",
        "-oa.zip -- -strange-name summer"
    ];
    for (const line : string in lines) {
        print("> " + line);
        show(line.words()) catch e {
            print(e.message);
        };
    }
    return 0;
}
```

```text output
> -vv --output=a.zip -x *.o -x*.log photos
output   a.zip
exclude  [*.o *.log]
verbose  2
source   photos
label    false
> -oa.zip -- -strange-name summer
output   a.zip
exclude  []
verbose  0
source   -strange-name
label    true
```

## Alt komutlar

`command`, kendi seçenekleri ve argümanları olan yeni bir `Cli` döndürür. Komut, seçenek olmayan ilk sözcük olmalıdır. Dıştaki komutun seçenekleri adından önce, alt komutunkiler sonra yazılır. İç içe komutta `command()` iki adı birden verir, örneğin `remote add`.

```saqut title="commands.sqt"
import { newCli, Cli, CliResult } from "cli";

Cli declare() {
    let cli : Cli = newCli("notes", "Keeps short notes.");
    cli.flag("quiet", "q", "print less");
    let add : Cli = cli.command("add", "write a note");
    add.argument("text", "the note");
    add.option("tag", "t", "NAME", "label it");
    cli.command("list", "show all notes");
    return cli;
}

Result<void> run(words : string[]) {
    let given : CliResult = declare().parse(words)?;
    if (given.wantsHelp()) {
        print(given.help());
        return;
    }
    let chosen : string = given.command() ?? "(none)";
    print("command: " + chosen);
    if (chosen == "add") {
        print("text: " + (given.argument("text") ?? "")
              + ", tag: " + (given.option("tag") ?? "-"));
    }
    return;
}

int main() {
    let lines : string[] = ["-q add milk --tag shop", "list", "add --help", ""];
    for (const line : string in lines) {
        print("> " + line);
        run(line.words()) catch e {
            print(e.message);
        };
    }
    print(declare().help());
    return 0;
}
```

```text output
> -q add milk --tag shop
command: add
text: milk, tag: shop
> list
command: list
> add --help
Usage: notes add [options] <text>

write a note

Arguments:
  text  the note

Options:
  -t, --tag NAME  label it
  -h, --help      show this help
> 
command: (none)
Usage: notes [options] <command>

Keeps short notes.

Options:
  -q, --quiet  print less
  -h, --help   show this help

Commands:
  add   write a note
  list  show all notes
```

## Kullanıcının yaptığı hatalar

`parse` yanlış sözcüğü söyler, yakın bir ad varsa önerir.

```saqut title="clierrors.sqt"
import { newCli, Cli, CliResult } from "cli";

int main() {
    let cli : Cli = newCli("pack", "Packs files.");
    cli.option("output", "o", "FILE", "where to write");
    cli.flag("verbose", "v", "say more");
    cli.argument("source", "the folder to pack");

    let lines : string[] = ["--verbos src", "--output", "--verbose=yes src", "-z src", "",
                            "a b"];
    for (const line : string in lines) {
        let given : CliResult = cli.parse(line.words()) catch e {
            print(e.message);
            continue;
        };
        print("ok");
    }
    return 0;
}
```

```text output
unknown option --verbos, did you mean --verbose?
option --output needs a value
option --verbose takes no value
unknown option -z
missing argument <source>
unexpected argument 'b'
```

## Sık yapılan yanlışlar

Hiç tarif etmediğiniz bir adı sormak programdaki bir yanlıştır; "verilmedi" demek yerine panic olur:

```saqut title="undeclared.sqt"
import { newCli, Cli, CliResult } from "cli";

int main() {
    let cli : Cli = newCli("pack", "Packs files.");
    cli.flag("verbose", "v", "say more");
    let given : CliResult = cli.parse([]) catch e {
        print(e.message);
        return 1;
    };
    print(given.flag("verbos"));
    return 0;
}
```

```text panic
panic: the name is not defined on this Cli at undeclared.sqt:10:11
```

Tarifin kendisindeki yanlışı `parse` hata olarak bildirir:

```saqut title="declaration.sqt" exit=1
import { newCli, Cli, CliResult } from "cli";

int main() {
    let cli : Cli = newCli("pack", "Packs files.");
    cli.optionalArgument("target", "where to");
    cli.argument("source", "what to pack");
    let given : CliResult = cli.parse(["a"]) catch e {
        print(e.message);
        return 1;
    };
    return 0;
}
```

```text output
command line declaration of pack: required argument source comes after an optional one
```

## Alıştırma

`--verbose` bayrağı ile `a` ve `b` argümanları olan `add` programını yazın, toplamlarını yazdırın. `-v 3 4` sözcükleriyle deneyin.

<details>
<summary>Cevap</summary>

```saqut title="addcli.sqt"
import { newCli, Cli, CliResult } from "cli";

Result<void> run(words : string[]) {
    let cli : Cli = newCli("add", "Adds two numbers.");
    cli.flag("verbose", "v", "show the numbers");
    cli.argument("a", "first number");
    cli.argument("b", "second number");

    let given : CliResult = cli.parse(words)?;
    let a : int = int.parse(given.argument("a") ?? "")?;
    let b : int = int.parse(given.argument("b") ?? "")?;
    if (given.flag("verbose")) {
        print(a.toString() + " + " + b.toString());
    }
    print(a + b);
    return;
}

int main() {
    run(["-v", "3", "4"]) catch e {
        print(e.message);
        return 1;
    };
    return 0;
}
```

```text output
3 + 4
7
```

</details>

Sırada: [log](/tr/log/).
