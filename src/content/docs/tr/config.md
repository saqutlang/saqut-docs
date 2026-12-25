---
title: "ini, dotenv, toml"
description: "INI, .env ve TOML dosyalarından ayar okuyun."
---

Programlar ayarlarını (port, ad, yol) kodu değiştirmeden değiştirilebilsin diye dosyada tutar. saQut yaygın üç biçimi okur:

| Modül | Görünüşü | Ne için |
|---|---|---|
| `ini` | `[bölüm]` ve `anahtar = değer` satırları | basit ayarlar |
| `dotenv` | `.env` dosyasında `AD=değer` satırları | ortam değişkenleri, parolalar |
| `toml` | INI gibi; sayılar, listeler ve iç içe tablolar | daha zengin ayarlar |

Üçü de `string` ayrıştırır. Dosyayı önce [`fs`](/tr/fs/) ve [`utf8`](/tr/encoding/) ile okuyun. Yanlışlar [`Result`](/tr/errors/) hatası olarak döner.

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

Üyeler:

- `Ini newIni()`, `Result<Ini> parseIni(text : string)`
- `opt<string> get(section : string, key : string)`, `bool has(section : string, key : string)`
- `string[] sections()`, `string[] keys(section : string)`
- `void set(section : string, key : string, value : string)`, `void remove(section : string, key : string)`, `void removeSection(section : string)`
- `Result<string> toString()`<br />ayarları geri yazar; özgün metnin yorumları ve düzeni korunmaz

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

- `Result<EnvEntry[]> parseEnvFile(text : string)`<br />çiftleri sırayla verir. `EnvEntry` `sys` modülündendir; `name` ve `value` alanları vardır. Satır `export` ile başlayabilir. Hiçbir şey açılmaz: `$HOME` yazıldığı gibi kalır.

- `Result<void> loadEnvFile(path : string)`<br />dosyayı okur ve henüz ayarlanmamış değişkenleri ayarlar. Programın başlatıldığı ortam dosyadan önce gelir.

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

Okuma:

- `Result<Toml> parseToml(text : string)`
- `has(name)`, `Result<Toml> get(name)`<br />`get("a.b")` `a` içindeki `b`'yi değil, adı `a.b` olan anahtarı sorar
- `getString`, `getBool`, `getInt`, `getLong`, `getDouble`, `getDate`<br />bir anahtarın değeri, `Result` olarak
- `asString`, `asBool`, `asInt`, `asLong`, `asDouble`, `asDate`<br />bu değerin kendisi
- dizide `items()`, tabloda `keys()`, ikisinde `count()`
- `isString`, `isInt`, `isDouble`, `isNumber`, `isBool`, `isDate`, `isArray`, `isTable`

Tarih ya da saat, dosyada yazıldığı metin olarak tutulur.

Kurma ve yazma:

- `Toml newTomlTable()`, `Toml newTomlArray()`
- tabloda `set(name, value)`, dizide `push(value)`; değer `Toml`, `string`, `int`, `long`, `double` ya da `bool`
- `Result<string> toString()`

Tablo olmayan bir şeyde `set` ya da dizi olmayanda `push` programı panic ile durdurur. Eklenen değer kopyalanmaz: sonradan yapılan değişiklik kapsayanda görünür.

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
