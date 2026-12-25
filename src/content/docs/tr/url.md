---
title: "url"
description: "Web adreslerini parçalayın, birleştirin ve sorgu dizesi kurun."
tableOfContents:
  maxHeadingLevel: 4
---

**URL** web adresidir. Parçaları vardır: *şema* (`http`), *sunucu adı* (`example.com`), isteğe bağlı *port*, *yol*, isteğe bağlı *sorgu* (`?` sonrası) ve *parça* (`#` sonrası). `url` modülü adresleri böler ve kurar. Hiçbir yere bağlanmaz; onu [`http`](/tr/http/) yapar.

## Başvuru

Adlar `"url"`'den import ister; metotlar istemez.

**Hata tipleri**: her giriş [hatasının](/tr/errors/) `type` değerini söyler.

### parseUrl

```saqut signature
Result<Url> parseUrl(text : string)
```

Tam bir adresi parçalarına ayırır.

**Parametreler**

- **text** (`string`): adres

**Hatalar**: `scheme://` yoktur, host yoktur (yalnız `file` hostsuz olabilir) ya da izin verilmeyen karakter vardır.

**Hata tipi**: `InvalidData`.

### Url

```saqut signature
struct Url {
    scheme : string;
    user : opt<string>;
    host : string;
    port : opt<int>;
    path : string;
    query : opt<string>;
    fragment : opt<string>;
}
```

Parçalanmış adres. `scheme` ve `host` küçük harftir; `path`, `query`, `fragment` yüzde kodlu kalır, `?` ve `#` olmadan.

**Alanlar**

- **scheme** (`string`): `http` gibi
- **user** (`opt<string>`): varsa kullanıcı kısmı
- **host** (`string`): sunucu; IPv6 köşeli parantezsiz
- **port** (`opt<int>`): yazıldıysa port
- **path** (`string`): `.` ve `..` çözülmüş halde
- **query** (`opt<string>`): varsa `?`'den sonrası
- **fragment** (`opt<string>`): varsa `#`'ten sonrası

#### Url.toString

```saqut signature
string toString()
```

Adresi metin olarak verir.

### resolveUrl

```saqut signature
Result<string> resolveUrl(
    base : string,
    reference : string
)
```

Bir sayfadaki bağlantının gösterdiği adres.

**Parametreler**

- **base** (`string`): sayfanın adresi
- **reference** (`string`): bağlantı, örneğin `Location` başlığı

**Hatalar**: Taban ya da bağlantı geçerli adres değildir.

**Hata tipi**: `InvalidData`.

### parseQuery

```saqut signature
QueryPair[] parseQuery(text : string)
```

`a=1&b=2` çiftleri; çözülmüş, sırayla, tekrarlarla. `=` olmayan parçanın değeri boştur.

**Parametreler**

- **text** (`string`): `?` olmadan sorgu

### buildQuery

```saqut signature
string buildQuery(pairs : QueryPair[])
```

Sorgu dizesi kurar; boşluk `+` olur.

**Parametreler**

- **pairs** (`QueryPair[]`): adlar ve değerler

### QueryPair

```saqut signature
struct QueryPair {
    name : string;
    value : string;
}
```

Sorgu dizesinin çözülmüş bir ad-değer çifti.

**Alanlar**

- **name** (`string`): ad
- **value** (`string`): değer

## İlk örnek

```saqut title="parts.sqt"
import { parseUrl, Url } from "url";

Result<void> run() {
    let url : Url = parseUrl("HTTP://ada@Example.com:8080/a/b/../c%20d?q=1&x=#top")?;
    print(url.scheme);
    print(url.user ?? "-");
    print(url.host);
    print(url.port);
    print(url.path);
    print(url.query ?? "-");
    print(url.fragment ?? "-");
    print(url.toString());
    return;
}

int main() {
    run() catch e {
        print(e.message);
    };
    return 0;
}
```

```text output
http
ada
example.com
8080
/a/c%20d
q=1&x=
top
http://ada@example.com:8080/a/c%20d?q=1&x=#top
```

## Satır satır

`parseUrl(text)` bir [`Result<Url>`](/tr/errors/) döndürür. Şema ve sunucu adı küçük harfe çevrilir, yoldaki `.` ve `..` çözülür. Yol, sorgu ve parça, `%20` kodlarıyla birlikte yazıldığı gibi kalır. `toString()` adresi yeniden metin yapar.

## Bağlantılar

```saqut title="resolve.sqt"
import { resolveUrl } from "url";

Result<void> run() {
    let page : string = "http://example.com/docs/guide/intro.html?v=2";
    print(resolveUrl(page, "setup.html")?);
    print(resolveUrl(page, "../api/")?);
    print(resolveUrl(page, "/home")?);
    print(resolveUrl(page, "?v=3")?);
    print(resolveUrl(page, "//other.org/x")?);
    print(resolveUrl(page, "http://third.net/")?);
    return;
}

int main() {
    run() catch e {
        print(e.message);
    };
    return 0;
}
```

```text output
http://example.com/docs/guide/setup.html
http://example.com/docs/api/
http://example.com/home
http://example.com/docs/guide/intro.html?v=3
http://other.org/x
http://third.net/
```

## Sorgu dizeleri

Sorguda boşluk `+`, öteki özel baytlar `%XX` olarak yazılır. `parseQuery` onları çözer, tekrarlanan adları tutar ve `=` içermeyen parçaya boş değer verir. `buildQuery` kodlar.

```saqut title="query.sqt"
import { parseQuery, buildQuery, QueryPair } from "url";

int main() {
    for (const pair : QueryPair in parseQuery("name=Ada+Lovelace&city=%C4%B0zmir&tag=a&tag=b&debug")) {
        print(pair.name + " = [" + pair.value + "]");
    }
    let pairs : QueryPair[] = [{name = "q", value = "cats & dogs"},
                               {name = "page", value = "2"}];
    print(buildQuery(pairs));
    return 0;
}
```

```text output
name = [Ada Lovelace]
city = [İzmir]
tag = [a]
tag = [b]
debug = []
q=cats+%26+dogs&page=2
```

## Sık yapılan yanlışlar

Ayrıştırma katıdır. Adres `scheme://` ile başlamalıdır; boşluk, ASCII dışı bayt ve iki on altılık rakam izlemeyen `%` hatadır. Onları önce kodlayın, örneğin [`urlEncode`](/tr/encoding/) ile.

```saqut title="urlerrors.sqt"
import { parseUrl, Url } from "url";

void attempt(text : string) {
    let url : Url = parseUrl(text) catch e {
        print(e.message);
        return;
    };
    print("ok: " + url.host);
}

int main() {
    attempt("example.com/a");
    attempt("http://example.com/a b");
    attempt("http://example.com:99999/");
    attempt("http://example.com/100%");
    attempt("http://[::1]:80/");
    return 0;
}
```

```text output
parseUrl: expected `scheme://` at the start of "example.com/a"
parseUrl: a space, control byte or non-ASCII byte at byte 20
parseUrl: bad port "99999" in "http://example.com:99999/"
parseUrl: `%` without two hexadecimal digits at byte 22
ok: ::1
```

## Alıştırma

`http://example.com/search?q=red+apple&page=3` adresindeki `page` değerini yazdırın.

<details>
<summary>Cevap</summary>

```saqut title="urlans.sqt"
import { parseUrl, parseQuery, Url, QueryPair } from "url";

Result<void> run() {
    let url : Url = parseUrl("http://example.com/search?q=red+apple&page=3")?;
    for (const pair : QueryPair in parseQuery(url.query ?? "")) {
        if (pair.name == "page") {
            print(pair.value);
        }
    }
    return;
}

int main() {
    run() catch e {
        print(e.message);
    };
    return 0;
}
```

```text output
3
```

</details>

Sırada: [cli](/tr/cli-module/).
