---
title: "http"
description: "Web sunucusu yazın, web istekleri gönderin."
---

**HTTP** web'in protokolüdür. **Sunucu** istek bekler; **istemci** (tarayıcı ya da programınız) bir istek gönderir ve **yanıt** alır: `200` (tamam) ya da `404` (yok) gibi bir durum sayısı, birkaç **başlık** (ad ve değer satırları) ve bir **gövde** (içerik). `http` modülü iki tarafı da yapar.

**HTTPS yoktur.** Sunucu düz HTTP konuşur, istemci `https://` adreslerini reddeder. Bir siteyi HTTPS ile sunmak için sunucunuzun önüne nginx gibi bir program koyun; bkz. [HTTPS](#https).

## En küçük sunucu

Bu program her isteğe `hello` diye yanıt verir. Ctrl+C ile durdurana kadar çalışır.

```saqut fragment title="first.sqt"
import { httpListen, textResponse, HttpServer, HttpExchange } from "http";

int main() {
    let server : HttpServer = httpListen("127.0.0.1", 8080) catch e {
        print(e.message);
        return 1;
    };
    print("open http://127.0.0.1:8080/");
    while (true) {
        let exchange : HttpExchange = server.accept() catch e {
            print(e.message);
            return 1;
        } else {
            break;
        };
        exchange.reply(textResponse(200, "hello\n")) catch e {
            print(e.message);
        };
    }
    return 0;
}
```

`saqut run first.sqt` ile başlatın, sonra tarayıcıda `http://127.0.0.1:8080/` adresini açın.

- `httpListen(address, port)` sunucuyu açar. `127.0.0.1`, yalnız kendi bilgisayarınız ulaşabilir demektir; `0.0.0.0` ağa açar. Port `0` verilirse sistem boş bir port seçer, hangisi olduğunu `server.port` söyler.
- `server.accept()` sıradaki isteği bekler. `server.close()` sonrasında `null` verir, döngü biter.
- `exchange.request` istenen şeydir; `exchange.reply(...)` yanıtlar.
- `struct HttpServer`<br />dinleyen sunucu; `port` gerçekte aldığı porttur
- `struct HttpExchange`<br />bir istek ve onu yanıtlamanın yolu

Bu sayfadaki öteki örnekler kendi sunucularına istek gönderir; böylece çalıştırıp sonucu görebilirsiniz. `spawn serve(copy server)` sunucuyu başka bir [thread](/tr/threads/)'de çalıştırır, `main` ise istemci olur.

```saqut title="once.sqt"
import { httpListen, httpGet, textResponse, HttpServer, HttpExchange, HttpResponse } from "http";

void serve(server : HttpServer) {
    while (true) {
        let exchange : HttpExchange = server.accept() catch e {
            print(e.message);
            return;
        } else {
            break;
        };
        print("request: " + exchange.request.method + " " + exchange.request.path);
        exchange.reply(textResponse(200, "hello")) catch e {
            print(e.message);
        };
    }
}

Result<void> run() {
    let server : HttpServer = httpListen("127.0.0.1", 0)?;
    spawn serve(copy server);

    let address : string = "http://127.0.0.1:" + server.port.toString();
    let response : HttpResponse = httpGet(address + "/")?;
    print("answer: " + response.status.toString() + " " + (response.body as string));
    server.close();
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
request: GET /
answer: 200 hello
```

## Yönlendirme

İstekte `method` (`"GET"`, `"POST"`), `path`, `query`, `headers` ve `body` vardır. Bunlara bakıp yanıt seçmeye **yönlendirme** (routing) denir. Düz bir fonksiyondur:

```saqut title="routes.sqt"
import { httpListen, httpFetch, textResponse, headerValue, matchPath, HttpServer, HttpExchange,
         HttpRequest, HttpResponse, HttpFetch, HttpHeader } from "http";

HttpResponse route(request : HttpRequest) {
    switch (request.method + " " + request.path) {
        case "GET /":
            return textResponse(200, "home");
        case "POST /echo":
            return textResponse(200, request.body as string);
        case "GET /agent":
            return textResponse(200, headerValue(request.headers, "User-Agent") ?? "unknown");
        default:
    }
    let found : string[] = matchPath("/users/:id", request.path) ?? [];
    if (found.length == 1) {
        return textResponse(200, "user " + found[0]);
    }
    return textResponse(404, "not found");
}

void serve(server : HttpServer) {
    while (true) {
        let exchange : HttpExchange = server.accept() catch e {
            print(e.message);
            return;
        } else {
            break;
        };
        exchange.reply(route(exchange.request)) catch e {
            print(e.message);
        };
    }
}

Result<void> ask(base : string, method : string, path : string, body : string) {
    let headers : HttpHeader[] = [{name = "User-Agent", value = "demo"}];
    let fetch : HttpFetch = {url = base + path, method = method, headers = headers,
                             body = body as byte[]};
    let response : HttpResponse = httpFetch(fetch)?;
    print(method + " " + path + " -> " + response.status.toString() + " "
          + (response.body as string));
    return;
}

Result<void> run() {
    let server : HttpServer = httpListen("127.0.0.1", 0)?;
    spawn serve(copy server);
    let base : string = "http://127.0.0.1:" + server.port.toString();
    ask(base, "GET", "/", "")?;
    ask(base, "POST", "/echo", "hi there")?;
    ask(base, "GET", "/agent", "")?;
    ask(base, "GET", "/users/42", "")?;
    ask(base, "GET", "/users/42/posts", "")?;
    server.close();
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
GET / -> 200 home
POST /echo -> 200 hi there
GET /agent -> 200 demo
GET /users/42 -> 200 user 42
GET /users/42/posts -> 404 not found
```

- `textResponse(status, text)` düz metin yanıtı yapar.
- `headerValue(headers, name)` o addaki ilk başlığı (büyük küçük harf fark etmez) ya da `null` verir. İsteğin başlık adları küçük harflidir.
- `matchPath("/users/:id", path)` `:adlar`ın yerinde duran parçaları verir; yolun şekli başkaysa `null`.
- `struct HttpRequest`<br />istenen şey: `method`, `path`, `query`, `headers`, `body`

`exchange.address` istemcinin sayısal adresidir (araya vekil sunucu varsa onunki).

## JSON

JSON veri için bir metin biçimidir. `json` modülü okur ve yazar. `Content-Type` başlığını kendiniz verirsiniz. saQut metninde `{` ve `}` iki kez yazılır.

```saqut title="json.sqt"
import { httpListen, httpFetch, textResponse, HttpServer, HttpExchange, HttpResponse, HttpHeader,
         HttpFetch } from "http";
import { parseJson, newJsonObject, Json } from "json";

Result<HttpResponse> greet(body : string) {
    let asked : Json = parseJson(body)?;
    let answer : Json = newJsonObject();
    answer.set("greeting", "hello " + asked.getString("name")?);
    let headers : HttpHeader[] = [{name = "Content-Type", value = "application/json"}];
    let response : HttpResponse = {status = 200, headers = headers,
                                   body = answer.toString()? as byte[]};
    return response;
}

void serve(server : HttpServer) {
    while (true) {
        let exchange : HttpExchange = server.accept() catch e {
            print(e.message);
            return;
        } else {
            break;
        };
        let response : HttpResponse = greet(exchange.request.body as string) catch e {
            yield textResponse(400, e.message);
        };
        exchange.reply(response) catch e {
            print(e.message);
        };
    }
}

Result<void> send(url : string, text : string) {
    let fetch : HttpFetch = {url = url, method = "POST", body = text as byte[]};
    let response : HttpResponse = httpFetch(fetch)?;
    print(response.status.toString() + " " + (response.body as string));
    return;
}

Result<void> run() {
    let server : HttpServer = httpListen("127.0.0.1", 0)?;
    spawn serve(copy server);
    let url : string = "http://127.0.0.1:" + server.port.toString() + "/greet";
    send(url, "{{\"name\": \"Ada\"}}")?;
    send(url, "{{\"name\": 5}}")?;
    server.close();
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
200 {"greeting":"hello Ada"}
400 field "name": expected a string, found the number 5
```

`HttpResponse`; `status`, `headers` ve `body` alanlı bir [struct](/tr/structs/)'tır. `HttpHeader`'da `name` ve `value` vardır. `Content-Length` ve `Connection` başlıklarını sunucu kendisi yazar; onları vermek hatadır.

## Dosyalar

- `HttpResponse fileResponse(root : string, request : HttpRequest)`<br />klasörün altındaki bir dosyayla yanıt verir: klasör için `index.html`, olmayan ya da adı `.` ile başlayan için 404, yalnız `GET` ve `HEAD`. Dosyanın tamamını belleğe okur.

- `Result<void> replyFile(path : string)`, `Result<void> replyFile(path : string, headers : HttpHeader[])`<br />dosyayı parça parça gönderir; büyük dosya belleği doldurmaz. `Range` (dosyanın bir bölümü, durum 206) ve `ETag` / `Last-Modified` (istemcide dosya zaten varsa durum 304) işlerini de yapar. İkinci argüman başlık ekler. Yol olduğu gibi kullanılır; onu doğrudan istekten kurmayın.

```saqut title="files.sqt"
import { httpListen, httpFetch, fileResponse, mimeType, headerValue, HttpServer,
         HttpExchange, HttpResponse, HttpHeader, HttpFetch } from "http";
import { mkdir, writeFile } from "fs";
import { encode } from "utf8";

void serve(server : HttpServer) {
    while (true) {
        let exchange : HttpExchange = server.accept() catch e {
            print(e.message);
            return;
        } else {
            break;
        };
        if (exchange.request.path == "/download") {
            exchange.replyFile("public/index.html") catch e {
                print(e.message);
            };
        } else if (exchange.request.path == "/report") {
            let extra : HttpHeader[] = [{name = "Content-Disposition",
                                         value = "attachment; filename=report.html"}];
            exchange.replyFile("public/index.html", extra) catch e {
                print(e.message);
            };
        } else {
            exchange.reply(fileResponse("public", exchange.request)) catch e {
                print(e.message);
            };
        }
    }
}

Result<void> show(base : string, path : string, range : string) {
    let fetch : HttpFetch = {url = base + path};
    if (range != "") {
        fetch.headers = [{name = "Range", value = range}];
    }
    let response : HttpResponse = httpFetch(fetch)?;
    print(path + " " + response.status.toString() + " "
          + (headerValue(response.headers, "Content-Type") ?? "-") + " "
          + response.body.length.toString() + " bytes");
    return;
}

Result<void> run() {
    mkdir("public")?;
    writeFile("public/index.html", encode("<h1>Welcome</h1>"))?;
    writeFile("public/.secret", encode("password"))?;

    let server : HttpServer = httpListen("127.0.0.1", 0)?;
    spawn serve(copy server);
    let base : string = "http://127.0.0.1:" + server.port.toString();
    show(base, "/", "")?;
    show(base, "/missing.css", "")?;
    show(base, "/.secret", "")?;
    show(base, "/download", "")?;
    show(base, "/download", "bytes=0-3")?;
    show(base, "/report", "")?;
    print(mimeType("photo.png"));
    print(mimeType("data.unknown"));
    server.close();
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
/ 200 text/html; charset=utf-8 16 bytes
/missing.css 404 text/plain; charset=utf-8 10 bytes
/.secret 404 text/plain; charset=utf-8 10 bytes
/download 200 text/html; charset=utf-8 16 bytes
/download 206 text/html; charset=utf-8 4 bytes
/report 200 text/html; charset=utf-8 16 bytes
image/png
application/octet-stream
```

- `string mimeType(path : string)`<br />uzantının karşılık geldiği içerik tipidir.

## Formlar

Tarayıcı basit bir formu `application/x-www-form-urlencoded` olarak gönderir. İsteğin şu iki metodu onu çözer. İkisi de [url](/tr/url/) modülünün `QueryPair` dizisini verir.

- `Result<QueryPair[]> formPairs()`<br />gövdedeki formun alanları
- `QueryPair[] queryPairs()`<br />adresin `?` sonrası

```saqut title="form.sqt"
import { httpListen, httpFetch, textResponse, HttpServer, HttpExchange, HttpRequest, HttpResponse,
         HttpFetch } from "http";
import { QueryPair } from "url";

Result<string> describe(request : HttpRequest) {
    let text : string = "";
    for (const pair : QueryPair in request.queryPairs()) {
        text = text + "query " + pair.name + "=" + pair.value + "\n";
    }
    for (const pair : QueryPair in request.formPairs()?) {
        text = text + "form " + pair.name + "=" + pair.value + "\n";
    }
    return text;
}

void serve(server : HttpServer) {
    while (true) {
        let exchange : HttpExchange = server.accept() catch e {
            print(e.message);
            return;
        } else {
            break;
        };
        let text : string = describe(exchange.request) catch e {
            yield e.message;
        };
        exchange.reply(textResponse(200, text)) catch e {
            print(e.message);
        };
    }
}

Result<void> run() {
    let server : HttpServer = httpListen("127.0.0.1", 0)?;
    spawn serve(copy server);
    let base : string = "http://127.0.0.1:" + server.port.toString();
    let fetch : HttpFetch = {url = base + "/signup?from=home+page", method = "POST",
                             body = "name=Ada+Lovelace&city=%C4%B0zmir" as byte[]};
    fetch.headers = [{name = "Content-Type", value = "application/x-www-form-urlencoded"}];
    let response : HttpResponse = httpFetch(fetch)?;
    print(response.body as string);
    server.close();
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
query from=home page
form name=Ada Lovelace
form city=İzmir

```

## Çerezler

**Çerez** (cookie), sunucunun tarayıcıdan saklamasını ve sonraki isteklerde geri göndermesini istediği küçük bir değerdir.

- `QueryPair[] cookies(request : HttpRequest)`<br />istemcinin gönderdiği çerezler
- `Result<HttpHeader> setCookie(name : string, value : string, options : CookieOptions)`<br />`Set-Cookie` başlığını kurar

`CookieOptions`: `path`, `domain`, `maxAge` (saniye), `httpOnly`, `secure`, `sameSite` (`"Strict"`, `"Lax"`, `"None"`); hepsi verilmeyebilir.

```saqut title="cookie.sqt"
import { httpListen, httpFetch, textResponse, headerValue, cookies, setCookie, HttpServer,
         HttpExchange, HttpRequest, HttpResponse, HttpHeader, HttpFetch,
         CookieOptions } from "http";
import { QueryPair } from "url";

Result<HttpResponse> visit(request : HttpRequest) {
    for (const cookie : QueryPair in cookies(request)) {
        if (cookie.name == "visitor") {
            return textResponse(200, "welcome back, " + cookie.value);
        }
    }
    let options : CookieOptions = {path = "/", maxAge = 3600, httpOnly = true,
                                   sameSite = "Lax"};
    let response : HttpResponse = textResponse(200, "first visit");
    response.headers.push(setCookie("visitor", "ada", options)?);
    return response;
}

void serve(server : HttpServer) {
    while (true) {
        let exchange : HttpExchange = server.accept() catch e {
            print(e.message);
            return;
        } else {
            break;
        };
        let response : HttpResponse = visit(exchange.request) catch e {
            yield textResponse(500, e.message);
        };
        exchange.reply(response) catch e {
            print(e.message);
        };
    }
}

Result<void> run() {
    let server : HttpServer = httpListen("127.0.0.1", 0)?;
    spawn serve(copy server);
    let url : string = "http://127.0.0.1:" + server.port.toString() + "/";

    let first : HttpResponse = httpFetch({url = url})?;
    print(first.body as string);
    print(headerValue(first.headers, "Set-Cookie") ?? "no cookie");

    let fetch : HttpFetch = {url = url};
    fetch.headers = [{name = "Cookie", value = "visitor=ada"}];
    let second : HttpResponse = httpFetch(fetch)?;
    print(second.body as string);

    let options : CookieOptions = {};
    setCookie("name", "two words", options) catch e {
        print(e.message);
        yield {name = "", value = ""};
    };
    server.close();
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
first visit
visitor=ada; Path=/; Max-Age=3600; HttpOnly; SameSite=Lax
welcome back, ada
setCookie "name": the value holds a space, quote, comma, semicolon, backslash or control byte
```

İçinde boşluk ya da noktalı virgül olan bir değeri önce kodlayın, örneğin [encoding](/tr/encoding/) modülündeki `urlEncode` ile.

## Dosya yükleme

Dosya alanı olan form `multipart/form-data` gönderir. `parseMultipart(request)` onu `FormPart` değerlerine böler: `name`, `fileName` ve `contentType` (ikisi de `null` olabilir) ve `data` (baytlar). En çok 1000 parça.

```saqut title="multipart.sqt"
import { httpListen, httpFetch, textResponse, parseMultipart, HttpServer, HttpExchange,
         HttpRequest, HttpResponse, HttpFetch, FormPart } from "http";

Result<string> describe(request : HttpRequest) {
    let text : string = "";
    for (const part : FormPart in parseMultipart(request)?) {
        text = text + part.name + " file=" + (part.fileName ?? "-")
            + " type=" + (part.contentType ?? "-") + " data=" + (part.data as string) + "\n";
    }
    return text;
}

void serve(server : HttpServer) {
    while (true) {
        let exchange : HttpExchange = server.accept() catch e {
            print(e.message);
            return;
        } else {
            break;
        };
        let text : string = describe(exchange.request) catch e {
            yield e.message;
        };
        exchange.reply(textResponse(200, text)) catch e {
            print(e.message);
        };
    }
}

// What a browser sends for a form with a text field and a file field.
string formBody(mark : string) {
    let head : string = "--" + mark + "\r\nContent-Disposition: form-data; ";
    return head + "name=\"title\"\r\n\r\nholiday\r\n"
        + head + "name=\"photo\"; filename=\"sea.txt\"\r\n"
        + "Content-Type: text/plain\r\n\r\nwaves\r\n"
        + "--" + mark + "--\r\n";
}

Result<void> run() {
    let server : HttpServer = httpListen("127.0.0.1", 0)?;
    spawn serve(copy server);
    let fetch : HttpFetch = {url = "http://127.0.0.1:" + server.port.toString() + "/upload",
                             method = "POST", body = formBody("XYZ") as byte[]};
    fetch.headers = [{name = "Content-Type", value = "multipart/form-data; boundary=XYZ"}];
    let response : HttpResponse = httpFetch(fetch)?;
    print(response.body as string);
    server.close();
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
title file=- type=- data=holiday
photo file=sea.txt type=text/plain data=waves

```

`parseMultipart` bellekteki bir gövdede çalışır. Büyük dosyalar için dosyayı `PUT` gövdesi olarak gönderin ve parça parça okuyun (aşağıda Sınırlar).

## Parça parça yanıt

`exchange.start(status, headers)` durum ve başlıkları hemen gönderir ve bir `HttpBody` döndürür. Sonra `body.write(data)` bir parça gönderir, `body.close()` bitirir. Canlı güncellemeler için uygundur. İstemci gittiyse `write` hata döner. 60 saniye hiçbir şey yazılmazsa bağlantı kapatılır.

```saqut title="stream.sqt"
import { httpListen, httpOpen, HttpServer, HttpExchange, HttpHeader, HttpBody,
         HttpIncoming } from "http";
import { sleep } from "thread";

Result<void> count(exchange : HttpExchange) {
    let headers : HttpHeader[] = [{name = "Content-Type", value = "text/plain"}];
    let body : HttpBody = exchange.start(200, headers)?;
    for (let i : int = 1; i <= 3; i += 1) {
        body.write(("part " + i.toString() + "\n") as byte[])?;
        sleep(100);
    }
    body.close()?;
    return;
}

void serve(server : HttpServer) {
    while (true) {
        let exchange : HttpExchange = server.accept() catch e {
            print(e.message);
            return;
        } else {
            break;
        };
        count(exchange) catch e {
            print(e.message);
        };
    }
}

Result<void> run() {
    let server : HttpServer = httpListen("127.0.0.1", 0)?;
    spawn serve(copy server);
    let incoming : HttpIncoming = httpOpen(
        {url = "http://127.0.0.1:" + server.port.toString() + "/"})?;
    print(incoming.status);
    let all : string = "";
    while (true) {
        let part : byte[] = incoming.read(65536)?;
        if (part.isEmpty()) {
            break;
        }
        all = all + (part as string);
    }
    incoming.close();
    print(all);
    server.close();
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
200
part 1
part 2
part 3

```

## Sınırlar

`httpListen`'in makul sınırları vardır. Değiştirmek için bir `HttpServerOptions` verin; her alan atlanabilir.

| Alan | Anlamı | Varsayılan |
|---|---|---|
| `maxBody` | istek gövdesinin bayt sayısı | 1 MiB |
| `maxHeaderBytes` | başlık bölümünün bayt sayısı | 64 KiB |
| `requestTimeout` | isteğin tamamı için milisaniye; `streamBodies` ile tek `read` için de | 30000 |
| `idleTimeout` | açık tutulan bağlantının sessiz kalabileceği milisaniye | 60000 |
| `maxConnections` | aynı anda açık bağlantı | 1024 |
| `streamBodies` | `accept` gövde gelmeden döner; `exchange.read(max)` ile okunur | false |

Sınırı aşan isteği sunucu kendisi yanıtlar, programınıza hiç ulaşmaz. Bir isteği 60 saniye içinde yanıtlamalısınız, yoksa bağlantı kapatılır. İsteği elinde tutan thread panic ile ölürse 60 saniye beklenmez: istemci hemen `500` alır ([ne olunca ne durur](/tr/what-stops-when/)).

```saqut title="limits.sqt"
import { httpListen, httpFetch, textResponse, HttpServer, HttpExchange, HttpResponse, HttpFetch,
         HttpServerOptions } from "http";

Result<long> receive(exchange : HttpExchange) {
    let total : long = 0;
    while (true) {
        let part : byte[] = exchange.read(4096)?;
        if (part.isEmpty()) {
            break;
        }
        total += part.length as long;
    }
    return total;
}

void serve(server : HttpServer) {
    while (true) {
        let exchange : HttpExchange = server.accept() catch e {
            print(e.message);
            return;
        } else {
            break;
        };
        let size : long = receive(exchange) catch e {
            print(e.message);
            yield -1 as long;
        };
        exchange.reply(textResponse(200, size.toString() + " bytes")) catch e {
            print(e.message);
        };
    }
}

Result<void> send(url : string, size : int) {
    let data : byte[] = byte.create(size);
    let fetch : HttpFetch = {url = url, method = "PUT", body = data};
    let response : HttpResponse = httpFetch(fetch)?;
    print(response.status.toString() + " " + (response.body as string).trim());
    return;
}

Result<void> run() {
    let options : HttpServerOptions = {streamBodies = true, maxBody = 100000,
                                       requestTimeout = 5000};
    let server : HttpServer = httpListen("127.0.0.1", 0, options)?;
    spawn serve(copy server);
    let url : string = "http://127.0.0.1:" + server.port.toString() + "/";
    send(url, 50000)?;
    send(url, 200000)?;
    server.close();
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
200 50000 bytes
413 the body is too large
```

## Bağlantıyı devralma

WebSocket gibi bazı protokoller HTTP isteği olarak başlar, sonra bağlantıyı kendi mesajları için kullanır. `exchange.upgrade(headers)` `101 Switching Protocols` yanıtını verir ve bir [`net`](/tr/net/) `Connection`'ı döndürür. Kütüphane yalnız bağlantıyı verir, WebSocket'in kendisini değil.

```saqut title="upgrade.sqt"
import { httpListen, HttpServer, HttpExchange, HttpHeader } from "http";
import { tcpConnect, Connection } from "net";

Result<void> talk(exchange : HttpExchange) {
    let headers : HttpHeader[] = [{name = "Upgrade", value = "echo"}];
    let connection : Connection = exchange.upgrade(headers)?;
    let data : byte[] = connection.read(100)?;
    connection.write(data)?;
    connection.close();
    return;
}

void serve(server : HttpServer) {
    while (true) {
        let exchange : HttpExchange = server.accept() catch e {
            print(e.message);
            return;
        } else {
            break;
        };
        talk(exchange) catch e {
            print(e.message);
        };
    }
}

Result<void> run() {
    let server : HttpServer = httpListen("127.0.0.1", 0)?;
    spawn serve(copy server);
    let client : Connection = tcpConnect("127.0.0.1", server.port, 5000)?;
    client.write(("GET / HTTP/1.1\r\nHost: localhost\r\nUpgrade: echo\r\n"
                  + "Connection: Upgrade\r\n\r\n") as byte[])?;
    let answer : string = client.read(1000)? as string;
    print(answer.split("\r\n")[0]);
    client.write("ping" as byte[])?;
    print(client.read(100)? as string);
    client.close();
    server.close();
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
HTTP/1.1 101 Switching Protocols
ping
```

## İstemci

- `Result<HttpResponse> httpGet(url : string)`<br />bir adresi getirir
- `Result<HttpResponse> httpFetch(fetch : HttpFetch)`<br />her türlü istek; yanıtın tamamını toplar
- `Result<HttpIncoming> httpOpen(fetch : HttpFetch)`<br />başlıklar gelince döner; gövdeyi `read(max)` ile okuyun, sonra `close()`

404 gibi bir durum hata değildir; `response.status`'a bakın.

`HttpFetch`: `url` (zorunlu), `method` (`"GET"`), `headers`, `body`, `timeout` (milisaniye, 30000), `maxRedirects` (5), `maxBody` (16 MiB, `httpFetch` için). `Host`, `Content-Length`, `Connection`, `Transfer-Encoding`, `Upgrade` ve `Expect` başlıklarını kütüphane yazar; vermeyin. `HttpIncoming`'de `status`, `headers` ve `url` (yönlendirmelerden sonraki adres) vardır. `httpOpen` örneği yukarıda "Parça parça yanıt" bölümündedir; büyük indirmeler için onu kullanın.

**Yönlendirme yanıtı** (redirect) "başka adrese bak" diyen yanıttır. İstemci en çok `maxRedirects` kadarını izler.

```saqut title="redirect.sqt"
import { httpListen, httpFetch, fileResponse, headerValue, HttpServer, HttpExchange,
         HttpResponse, HttpFetch } from "http";
import { mkdir, writeFile } from "fs";
import { encode } from "utf8";

void serve(server : HttpServer) {
    while (true) {
        let exchange : HttpExchange = server.accept() catch e {
            print(e.message);
            return;
        } else {
            break;
        };
        exchange.reply(fileResponse("public", exchange.request)) catch e {
            print(e.message);
        };
    }
}

Result<void> run() {
    mkdir("public")?;
    mkdir("public/docs")?;
    writeFile("public/docs/index.html", encode("the docs"))?;

    let server : HttpServer = httpListen("127.0.0.1", 0)?;
    spawn serve(copy server);
    let url : string = "http://127.0.0.1:" + server.port.toString() + "/docs";

    let followed : HttpResponse = httpFetch({url = url})?;
    print(followed.status.toString() + " " + (followed.body as string));

    let fetch : HttpFetch = {url = url, maxRedirects = 0};
    let raw : HttpResponse = httpFetch(fetch)?;
    print(raw.status.toString() + " " + (headerValue(raw.headers, "Location") ?? "-"));
    server.close();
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
200 the docs
301 ./docs/
```

## Hatalar

```saqut title="errors.sqt"
import { httpGet, httpFetch, HttpResponse, HttpFetch } from "http";

void attempt(url : string) {
    let response : HttpResponse = httpGet(url) catch e {
        print(e.message);
        return;
    };
    print(response.status);
}

int main() {
    attempt("https://example.com/");
    attempt("127.0.0.1:8080");
    attempt("http://127.0.0.1:1/");
    return 0;
}
```

```text output
httpFetch "https://example.com/": https is not supported; put a proxy that speaks TLS (such as nginx) between this program and the server and use http://
httpFetch "127.0.0.1:8080": parseUrl: expected `scheme://` at the start of "127.0.0.1:8080"
httpFetch "http://127.0.0.1:1/": Connection refused
```

Sunucu fonksiyonları da aynı şekilde hata döndürür: port doluysa `httpListen`, başlık izinli değilse ya da istemci gitmişse `reply`.

## HTTPS

saQut şifreleme yapmaz. HTTPS sunmak için sertifikayı nginx tutsun, istekleri `127.0.0.1` üzerindeki programınıza iletsin. Kendi alan adınız ve sertifika yollarınızla en küçük yapılandırma:

```nginx
server {
    listen 443 ssl;
    server_name example.com;
    ssl_certificate     /etc/ssl/example.pem;
    ssl_certificate_key /etc/ssl/example.key;

    location / {
        proxy_pass http://127.0.0.1:8080;
    }
}
```

Vekil sunucunun arkasında `exchange.address` vekilin adresidir.

Dışarıya `https://` isteği için de aynı fikir geçerlidir: TLS konuşan yerel bir vekil ve programınızdan ona `http://`.

## Sık yapılan yanlış

Kendi `Content-Length` başlığınızı vermek. Bu başlığı sunucu yazar, bu yüzden `reply` yanıtı reddeder. İstek yine yanıtlanabilir:

```saqut title="mistake.sqt"
import { httpListen, httpGet, textResponse, HttpServer, HttpExchange, HttpResponse } from "http";

void serve(server : HttpServer) {
    while (true) {
        let exchange : HttpExchange = server.accept() catch e {
            print(e.message);
            return;
        } else {
            break;
        };
        let response : HttpResponse = textResponse(200, "hi");
        response.headers.push({name = "Content-Length", value = "2"});
        exchange.reply(response) catch e {
            print(e.message);
            exchange.reply(textResponse(500, "server error")) catch f {
                print(f.message);
            };
        };
    }
}

int main() {
    let server : HttpServer = httpListen("127.0.0.1", 0) catch e {
        print(e.message);
        return 1;
    };
    spawn serve(copy server);
    let response : HttpResponse = httpGet("http://127.0.0.1:" + server.port.toString() + "/")
        catch e {
            print(e.message);
            return 1;
        };
    print(response.status);
    server.close();
    return 0;
}
```

```text output
reply: header `Content-Length` is written by the library
500
```

Başlığı vermeyin.

## Alıştırma

`n` çarpı `n` ile yanıt veren `GET /square/:n` yolunu ekleyin; `n` sayı değilse 400 dönsün.

<details>
<summary>Cevap</summary>

```saqut title="square.sqt"
import { httpListen, httpGet, textResponse, matchPath, HttpServer, HttpExchange, HttpRequest,
         HttpResponse } from "http";

HttpResponse route(request : HttpRequest) {
    let found : string[] = matchPath("/square/:n", request.path) ?? [];
    if (found.length != 1) {
        return textResponse(404, "not found");
    }
    let n : int = int.parse(found[0]) catch e {
        return textResponse(400, "not a number");
    };
    return textResponse(200, (n * n).toString());
}

void serve(server : HttpServer) {
    while (true) {
        let exchange : HttpExchange = server.accept() catch e {
            print(e.message);
            return;
        } else {
            break;
        };
        exchange.reply(route(exchange.request)) catch e {
            print(e.message);
        };
    }
}

Result<void> ask(url : string) {
    let response : HttpResponse = httpGet(url)?;
    print(response.status.toString() + " " + (response.body as string));
    return;
}

Result<void> run() {
    let server : HttpServer = httpListen("127.0.0.1", 0)?;
    spawn serve(copy server);
    let base : string = "http://127.0.0.1:" + server.port.toString();
    ask(base + "/square/12")?;
    ask(base + "/square/dozen")?;
    server.close();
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
200 144
400 not a number
```

</details>

Sırada: [net](/tr/net/).
