---
title: "ini, dotenv, toml"
description: "INI, .env ve TOML dosyalarından ayar okuyun."
tableOfContents:
  maxHeadingLevel: 4
---

Programlar ayarlarını (port, ad, yol) kodu değiştirmeden değiştirilebilsin diye dosyada tutar. saQut yaygın üç biçimi okur:

| Modül | Görünüşü | Ne için |
|---|---|---|
| `ini` | `[bölüm]` ve `anahtar = değer` satırları | basit ayarlar |
| `dotenv` | `.env` dosyasında `AD=değer` satırları | ortam değişkenleri, parolalar |
| `toml` | INI gibi; sayılar, listeler ve iç içe tablolar | daha zengin ayarlar |

Üçü de `string` ayrıştırır. Dosyayı önce [`fs`](/tr/fs/) ve [`utf8`](/tr/encoding/) ile okuyun. Yanlışlar [`Result`](/tr/errors/) hatası olarak döner.

## Başvuru

`loadEnvFile` ve `parseEnvFile` `"dotenv"`'den, INI adları `"ini"`'den, TOML adları `"toml"`'dan import edilir. Metotlar import istemez.

**Hata tipleri**: her giriş [hatasının](/tr/errors/) `type` değerini söyler. "Sistemin nedeni", tipin işletim sisteminin bildirdiği nedene göre seçildiği anlamına gelir (`NotFound`, `AlreadyExists`, `PermissionDenied`, `InvalidArgument`, `Closed`, `ConnectionFailed`, `TimedOut`, `LimitReached`, `Unsupported` ya da `Other`); `e.code` de o nedenin adını tutar, örneğin `"ENOENT"`.

### parseIni

```saqut signature
Result<Ini> parseIni(text : string)
```

INI metnini okur. Biçim [INI](/tr/config/#ini) bölümünde anlatılır.

**Parametreler**

- **text** (`string`): metin

**Hatalar**: Bir satır bozuktur ya da metinde sıfır bayt vardır; ileti satır ve sütunu söyler.

**Hata tipi**: `InvalidData`.

### Ini struct

```saqut signature
struct Ini {
    sections : IniNames;
    contents : IniSection[];
}
```

Ayarlar: metin değerli anahtarlardan oluşan adlı bölümler. Bir thread'e gönderilebilir.

**Alanlar**

- **sections** (`IniNames`): modülün kendi alanı; değiştirmeyin
- **contents** (`IniSection[]`): modülün kendi alanı; değiştirmeyin

#### Ini.get

```saqut signature
opt<string> get(
    section : string,
    key : string
)
```

Anahtarın değeri ya da `null`.

**Parametreler**

- **section** (`string`): bölüm adı; ilk bölümden önceki anahtarlar için `""`
- **key** (`string`): anahtar adı

#### Ini.has

```saqut signature
bool has(section : string, key : string)
```

Anahtarın olup olmadığını söyler.

**Parametreler**

- **section** (`string`): bölüm adı; ilk bölümden önceki anahtarlar için `""`
- **key** (`string`): anahtar adı

#### Ini.sections

```saqut signature
string[] sections()
```

Bölüm adları, sırayla.

#### Ini.keys

```saqut signature
string[] keys(section : string)
```

Bölümün anahtarları, sırayla; bölüm yoksa boş.

**Parametreler**

- **section** (`string`): bölüm adı; ilk bölümden önceki anahtarlar için `""`

#### Ini.set

```saqut signature
void set(
    section : string,
    key : string,
    value : string
)
```

Değer atar; gerekirse bölüm eklenir.

**Parametreler**

- **section** (`string`): bölüm adı; ilk bölümden önceki anahtarlar için `""`
- **key** (`string`): anahtar adı
- **value** (`string`): değer

#### Ini.remove

```saqut signature
void remove(section : string, key : string)
```

Varsa anahtarı siler; bölüm kalır.

**Parametreler**

- **section** (`string`): bölüm adı; ilk bölümden önceki anahtarlar için `""`
- **key** (`string`): anahtar adı

#### Ini.removeSection

```saqut signature
void removeSection(section : string)
```

Varsa bölümü anahtarlarıyla siler.

**Parametreler**

- **section** (`string`): bölüm adı; ilk bölümden önceki anahtarlar için `""`

#### Ini.toString

```saqut signature
Result<string> toString()
```

Ayarları metin yapar; özgün metnin yorumları ve düzeni korunmaz.

**Hatalar**: Programın koyduğu bir ad ya da değer yazılamaz.

**Hata tipi**: `InvalidArgument`.

### newIni

```saqut signature
Ini newIni()
```

Boş ayarlar.

### loadEnvFile

```saqut signature
Result<void> loadEnvFile(path : string)
```

Dosyayı okur ve ortamda henüz olmayan değişkenleri ayarlar: programın başlatıldığı değer üstündür. Yinelenen adda son satır geçerlidir.

**Parametreler**

- **path** (`string`): dosya yolu

**Hatalar**: Dosya okunamaz ya da hatalıdır; o zaman hiçbir şey ayarlanmaz.

**Hata tipi**: Dosyadaki hata için `InvalidData`; öteki durumlarda sistemin nedeni.

### parseEnvFile

```saqut signature
Result<EnvEntry[]> parseEnvFile(
    text : string
)
```

`.env` metnindeki çiftleri sırayla, tekrarlarla verir. Ad ASCII harf, rakam ve `_` içerir, rakamla başlamaz. Satır `export` ile başlayabilir. Hiçbir şey genişletilmez: `$HOME` yazıldığı gibi kalır. `EnvEntry` [`sys`](/tr/sys/#enventry) modülündendir.

**Parametreler**

- **text** (`string`): metin

**Hatalar**: Bir satır bozuktur ya da metinde sıfır bayt vardır; ileti satır ve sütunu söyler.

**Hata tipi**: `InvalidData`.

### parseToml

```saqut signature
Result<Toml> parseToml(text : string)
```

TOML 1.0.0 metnini katı biçimde okur ve tablosunu verir.

**Parametreler**

- **text** (`string`): metin

**Hatalar**: Sözdizimi hatası, iki kez tanımlanan anahtar, 64 biti aşan sayı, olmayan tarih, 512'den derin iç içelik ya da UTF-8 olmayan metin. İleti satır ve sütunu söyler.

**Hata tipi**: Fazla derin iç içelik için `LimitReached`, öteki durumlar için `InvalidData`.

### Toml struct

```saqut signature
struct Toml {
    tag : TomlKind;
    payload : string;
    contents : opt<TomlContents>;
}
```

Tek bir TOML değeri: tablo, dizi ya da tekil değer. Bir thread'e gönderilebilir.

**Alanlar**

- **tag** (`TomlKind`): modülün kendi alanı; değiştirmeyin
- **payload** (`string`): modülün kendi alanı; değiştirmeyin
- **contents** (`opt<TomlContents>`): modülün kendi alanı; değiştirmeyin

#### Toml.isString

```saqut signature
bool isString()
```

Değerin metin olup olmadığını söyler.

#### Toml.isInt

```saqut signature
bool isInt()
```

Değerin tam sayı olup olmadığını söyler.

#### Toml.isDouble

```saqut signature
bool isDouble()
```

Değerin ondalıklı sayı olup olmadığını söyler.

#### Toml.isNumber

```saqut signature
bool isNumber()
```

Değerin tam ya da ondalıklı sayı olup olmadığını söyler.

#### Toml.isBool

```saqut signature
bool isBool()
```

Değerin mantıksal değer olup olmadığını söyler.

#### Toml.isDate

```saqut signature
bool isDate()
```

Değerin tarih, saat ya da ikisi olup olmadığını söyler.

#### Toml.isArray

```saqut signature
bool isArray()
```

Değerin dizi olup olmadığını söyler.

#### Toml.isTable

```saqut signature
bool isTable()
```

Değerin tablo olup olmadığını söyler.

#### Toml.asString

```saqut signature
Result<string> asString()
```

Bu değer, metin olarak.

**Hatalar**: Değer başka türdendir.

**Hata tipi**: `InvalidData`.

#### Toml.asBool

```saqut signature
Result<bool> asBool()
```

Bu değer, `bool` olarak.

**Hatalar**: Değer başka türdendir.

**Hata tipi**: `InvalidData`.

#### Toml.asInt

```saqut signature
Result<int> asInt()
```

Bu değer, `int` olarak.

**Hatalar**: Değer başka türdendir.

**Hata tipi**: `InvalidData`.

#### Toml.asLong

```saqut signature
Result<long> asLong()
```

Bu değer, `long` olarak.

**Hatalar**: Değer başka türdendir.

**Hata tipi**: `InvalidData`.

#### Toml.asDouble

```saqut signature
Result<double> asDouble()
```

Bu değer, `double` olarak.

**Hatalar**: Değer başka türdendir.

**Hata tipi**: `InvalidData`.

#### Toml.asDate

```saqut signature
Result<string> asDate()
```

Bu değer, tarih ya da saat, dosyada yazıldığı gibi olarak.

**Hatalar**: Değer başka türdendir.

**Hata tipi**: `InvalidData`.

#### Toml.has

```saqut signature
bool has(name : string)
```

Tabloda anahtar olup olmadığını söyler; değer tablo değilse `false`.

**Parametreler**

- **name** (`string`): anahtar

#### Toml.get

```saqut signature
Result<Toml> get(name : string)
```

Anahtarın değeri. `get("a.b")`, `a` içindeki `b`'yi değil `a.b` adlı anahtarı ister.

**Parametreler**

- **name** (`string`): anahtar

**Hatalar**: Değer tablo değildir ya da anahtar yoktur.

**Hata tipi**: Anahtar yoksa `NotFound`, değer tablo değilse `InvalidData`.

#### Toml.getString

```saqut signature
Result<string> getString(name : string)
```

[`Toml.get`](/tr/config/#tomlget) ve ardından [`Toml.asString`](/tr/config/#tomlasstring).

**Parametreler**

- **name** (`string`): anahtar

**Hatalar**: Değer tablo değildir, anahtar yoktur ya da değeri başka türdendir.

**Hata tipi**: Anahtar yoksa `NotFound`, tür uyuşmuyorsa `InvalidData`.

#### Toml.getBool

```saqut signature
Result<bool> getBool(name : string)
```

[`Toml.get`](/tr/config/#tomlget) ve ardından [`Toml.asBool`](/tr/config/#tomlasbool).

**Parametreler**

- **name** (`string`): anahtar

**Hatalar**: Değer tablo değildir, anahtar yoktur ya da değeri başka türdendir.

**Hata tipi**: Anahtar yoksa `NotFound`, tür uyuşmuyorsa `InvalidData`.

#### Toml.getInt

```saqut signature
Result<int> getInt(name : string)
```

[`Toml.get`](/tr/config/#tomlget) ve ardından [`Toml.asInt`](/tr/config/#tomlasint).

**Parametreler**

- **name** (`string`): anahtar

**Hatalar**: Değer tablo değildir, anahtar yoktur ya da değeri başka türdendir.

**Hata tipi**: Anahtar yoksa `NotFound`, tür uyuşmuyorsa `InvalidData`.

#### Toml.getLong

```saqut signature
Result<long> getLong(name : string)
```

[`Toml.get`](/tr/config/#tomlget) ve ardından [`Toml.asLong`](/tr/config/#tomlaslong).

**Parametreler**

- **name** (`string`): anahtar

**Hatalar**: Değer tablo değildir, anahtar yoktur ya da değeri başka türdendir.

**Hata tipi**: Anahtar yoksa `NotFound`, tür uyuşmuyorsa `InvalidData`.

#### Toml.getDouble

```saqut signature
Result<double> getDouble(name : string)
```

[`Toml.get`](/tr/config/#tomlget) ve ardından [`Toml.asDouble`](/tr/config/#tomlasdouble).

**Parametreler**

- **name** (`string`): anahtar

**Hatalar**: Değer tablo değildir, anahtar yoktur ya da değeri başka türdendir.

**Hata tipi**: Anahtar yoksa `NotFound`, tür uyuşmuyorsa `InvalidData`.

#### Toml.getDate

```saqut signature
Result<string> getDate(name : string)
```

[`Toml.get`](/tr/config/#tomlget) ve ardından [`Toml.asDate`](/tr/config/#tomlasdate).

**Parametreler**

- **name** (`string`): anahtar

**Hatalar**: Değer tablo değildir, anahtar yoktur ya da değeri başka türdendir.

**Hata tipi**: Anahtar yoksa `NotFound`, tür uyuşmuyorsa `InvalidData`.

#### Toml.items

```saqut signature
Result<Toml[]> items()
```

Dizinin değerleri: kopya değil, kendi listesi.

**Hatalar**: Değer dizi değildir.

**Hata tipi**: `InvalidData`.

#### Toml.keys

```saqut signature
Result<string[]> keys()
```

Tablonun anahtarlarının kopyası, sırayla.

**Hatalar**: Değer tablo değildir.

**Hata tipi**: `InvalidData`.

#### Toml.count

```saqut signature
Result<int> count()
```

Dizinin eleman ya da tablonun anahtar sayısı.

**Hatalar**: Değer ikisi de değildir.

**Hata tipi**: `InvalidData`.

#### Toml.set

```saqut signature
void set(name : string, value : Toml)
void set(name : string, value : string)
void set(name : string, value : int)
void set(name : string, value : long)
void set(name : string, value : double)
void set(name : string, value : bool)
```

Tabloya anahtar koyar.

**Parametreler**

- **name** (`string`): anahtar
- **value** (`Toml` ya da `string` ya da `int` ya da `long` ya da `double` ya da `bool`): bir `Toml` ya da düz değer; kopyalanmaz, sonraki değişiklik kapsayıcıda görünür

**Hatalar**: Bu değer tablo değilse panik verir.

#### Toml.push

```saqut signature
void push(value : Toml)
void push(value : string)
void push(value : int)
void push(value : long)
void push(value : double)
void push(value : bool)
```

Diziye ekler.

**Parametreler**

- **value** (`Toml` ya da `string` ya da `int` ya da `long` ya da `double` ya da `bool`): bir `Toml` ya da düz değer; kopyalanmaz, sonraki değişiklik kapsayıcıda görünür

**Hatalar**: Bu değer dizi değilse panik verir.

#### Toml.toString

```saqut signature
Result<string> toString()
```

Değeri TOML metni yapar; tabloda önce düz anahtarlar, sonra bölümler.

**Hatalar**: Metin UTF-8 değildir, ağaç 512'den derindir ya da çıktı 100 MB'ı aşar.

**Hata tipi**: UTF-8 olmayan metin için `InvalidArgument`; fazla derin iç içelik ya da fazla uzun metin için `LimitReached`.

### newTomlTable

```saqut signature
Toml newTomlTable()
```

Belge kurmak için boş tablo.

### newTomlArray

```saqut signature
Toml newTomlArray()
```

Boş dizi.

## INI

```saqut title="ini.sqt"
import { parseIni, newIni, Ini } from "ini";

Result<void> run() {
    let text : string = "; the server\ntitle = Shop\n[server]\nhost = localhost\n"
                        + "port = 8080\ngreeting = \"  hi  \"\n[user]\nname = Ada\n";
    let ini : Ini = parseIni(text)?;
    print(ini.get("server", "host") ?? "?");
    print(ini.get("", "title") ?? "?");
    print("[" + (ini.get("server", "greeting") ?? "") + "]");
    print(ini.get("server", "missing"));
    print(ini.has("user", "name"));
    print(ini.sections());
    print(ini.keys("server"));

    let port : int = int.parse(ini.get("server", "port") ?? "80")?;
    ini.set("server", "port", (port + 1).toString());
    ini.remove("server", "greeting");
    ini.removeSection("user");
    print(ini.toString()?);

    let fresh : Ini = newIni();
    fresh.set("window", "width", "800");
    print(fresh.toString()?);
    return;
}

int main() {
    run() catch e {
        print(e.message);
        return 1;
    };
    return 0;
}
```

```text output
localhost
Shop
[  hi  ]
null
true
["", "server", "user"]
["host", "port", "greeting"]
title = Shop

[server]
host = localhost
port = 8081

[window]
width = 800

```

İlk `[bölüm]` satırından önceki anahtarlar `""` bölümündedir. Adlar büyük küçük harfe duyarlıdır; ad ve değerlerin çevresindeki boşluklar atılır. `;` ya da `#` ile başlayan satırlar yorumdur. Boşlukları korumak için değer tek ya da çift tırnağa alınabilir. Tekrarlanan anahtar son değeri tutar. Tüm değerler metindir; sayıları `int.parse` ile çevirin.

## .env

**`.env` dosyası** ortam değişkenlerini tutar: programın sistemden aldığı adlandırılmış değerler (bkz. [sys](/tr/sys/)). Parolaların alışılmış yeridir; sürüm denetimine koymayın.

```saqut title="envparse.sqt"
import { parseEnvFile } from "dotenv";
import { EnvEntry } from "sys";

Result<void> run() {
    let text : string = "# keep secrets out of git\nDB_HOST=db\nexport DB_PORT = 5432\n"
                        + "PASSWORD='p#ss $word'\n";
    for (const entry : EnvEntry in parseEnvFile(text)?) {
        print(entry.name + " = " + entry.value);
    }
    return;
}

int main() {
    run() catch e {
        print(e.message);
        return 1;
    };
    return 0;
}
```

```text output
DB_HOST = db
DB_PORT = 5432
PASSWORD = p#ss $word
```

```saqut title="envload.sqt"
import { loadEnvFile } from "dotenv";
import { env, setEnv } from "sys";
import { writeFile } from "fs";

Result<void> run() {
    writeFile(".env", "APP_NAME=shop\nAPP_PORT=8080\n" as byte[])?;
    setEnv("APP_PORT", "9000")?;
    loadEnvFile(".env")?;
    print(env("APP_NAME") ?? "-");
    print(env("APP_PORT") ?? "-");
    return;
}

int main() {
    run() catch e {
        print(e.message);
        return 1;
    };
    return 0;
}
```

```text output
shop
9000
```

`APP_PORT` zaten ayarlıydı, bu yüzden dosya onu değiştirmedi.

## TOML

TOML'da tipler vardır. Okuyucu TOML 1.0.0'ı katı uygular. Dosya `Toml` değerlerinden bir ağaç olur: tablolar (addan değere), diziler ve tekil değerler.

```saqut title="toml.sqt"
import { parseToml, Toml } from "toml";

Result<void> run() {
    let text : string = "name = \"shop\"\nactive = true\nrate = 1.5\n"
                        + "big = 5000000000\nsince = 2026-12-25\n"
                        + "[server]\nport = 8080\nhosts = [\"a\", \"b\"]\n"
                        + "[[user]]\nname = \"Ada\"\n[[user]]\nname = \"Alan\"\n";
    let config : Toml = parseToml(text)?;
    print(config.getString("name")?);
    print(config.getBool("active")?);
    print(config.getDouble("rate")?);
    print(config.getLong("big")?);
    print(config.getDate("since")?);
    print(config.has("debug"));
    print(config.keys()?);

    let server : Toml = config.get("server")?;
    print(server.getInt("port")?);
    for (const host : Toml in server.get("hosts")?.items()?) {
        print(host.asString()?);
    }
    print(config.get("user")?.count()?);
    for (const user : Toml in config.get("user")?.items()?) {
        print(user.getString("name")?);
    }
    return;
}

int main() {
    run() catch e {
        print(e.message);
        return 1;
    };
    return 0;
}
```

```text output
shop
true
1.5
5000000000
2026-12-25
false
["name", "active", "rate", "big", "since", "server", "user"]
8080
a
b
2
Ada
Alan
```

```saqut title="tomlbuild.sqt"
import { newTomlTable, newTomlArray, Toml } from "toml";

Result<void> run() {
    let root : Toml = newTomlTable();
    root.set("name", "shop");
    root.set("version", 2);
    root.set("public", false);

    let ports : Toml = newTomlArray();
    ports.push(80);
    ports.push(443);
    let server : Toml = newTomlTable();
    server.set("ports", ports);
    root.set("server", server);

    print(root.toString()?);
    print(ports.isArray());
    print(root.isTable());
    print(root.get("name")?.isString());
    print(root.get("version")?.isInt());
    print(root.get("version")?.isNumber());
    print(root.get("version")?.asInt()?);
    return;
}

int main() {
    run() catch e {
        print(e.message);
        return 1;
    };
    return 0;
}
```

```text output
name = "shop"
version = 2
public = false

[server]
ports = [80, 443]

true
true
true
true
true
2
```

## Sık yapılan yanlışlar

Dosyadaki yanlış yerini söyler; yanlış türde değer istemek de hatadır:

```saqut title="cfgerrors.sqt"
import { parseIni, Ini } from "ini";
import { parseEnvFile } from "dotenv";
import { parseToml, Toml } from "toml";
import { EnvEntry } from "sys";

Result<void> ini() {
    let file : Ini = parseIni("[server]\nport 80\n")?;
    return;
}

Result<void> dotenv() {
    let entries : EnvEntry[] = parseEnvFile("A=1\n2B=2\n")?;
    return;
}

Result<void> toml() {
    let file : Toml = parseToml("port = 80\nport = 81\n")?;
    return;
}

Result<void> kind() {
    let file : Toml = parseToml("port = \"80\"\n")?;
    print(file.getInt("port")?);
    return;
}

int main() {
    ini() catch e {
        print(e.message);
    };
    dotenv() catch e {
        print(e.message);
    };
    toml() catch e {
        print(e.message);
    };
    kind() catch e {
        print(e.message);
    };
    return 0;
}
```

```text output
line 2, column 8: expected '=', found the end of the line
line 2, column 1: expected a name, found '2'
line 2, column 1: the key "port" is defined twice
key "port": expected an integer, found a string
```

## Alıştırma

TOML metnini okuyup `port`'u, dosyada yoksa `8080` döndüren bir fonksiyon yazın.

<details>
<summary>Cevap</summary>

```saqut title="cfgans.sqt"
import { parseToml, Toml } from "toml";

Result<int> port(text : string) {
    let config : Toml = parseToml(text)?;
    if (!config.has("port")) {
        return 8080;
    }
    return config.getInt("port")?;
}

int main() {
    let a : int = port("port = 3000") ?? -1;
    let b : int = port("name = \"x\"") ?? -1;
    print(a);
    print(b);
    return 0;
}
```

```text output
3000
8080
```

</details>

Sırada: [cli](/tr/cli-module/).
