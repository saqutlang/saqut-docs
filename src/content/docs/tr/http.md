---
title: "http"
description: "Web sunucusu yazın, web istekleri gönderin."
tableOfContents:
  maxHeadingLevel: 4
---

**HTTP** web'in protokolüdür. **Sunucu** istek bekler; **istemci** (tarayıcı ya da programınız) bir istek gönderir ve **yanıt** alır: `200` (tamam) ya da `404` (yok) gibi bir durum sayısı, birkaç **başlık** (ad ve değer satırları) ve bir **gövde** (içerik). `http` modülü iki tarafı da yapar.

**HTTPS yoktur.** Sunucu düz HTTP konuşur, istemci `https://` adreslerini reddeder. Bir siteyi HTTPS ile sunmak için sunucunuzun önüne nginx gibi bir program koyun; bkz. [HTTPS](#https).

## Başvuru

`http` modülünün dışa aktardığı bütün adlar. Bir ad şöyle içe aktarılır:
`import { httpListen, HttpServer } from "http";`. Metotlar için import gerekmez. Sonucu `Result`
olan bir fonksiyon başarısız olabilir; bunu `catch` ve `?` ile karşılamayı
[hatalar](/tr/errors/) sayfası anlatır.

**Hata tipleri**: her giriş [hatasının](/tr/errors/) `type` değerini söyler. "Sistemin nedeni", tipin işletim sisteminin bildirdiği nedene göre seçildiği anlamına gelir (`NotFound`, `AlreadyExists`, `PermissionDenied`, `InvalidArgument`, `Closed`, `ConnectionFailed`, `TimedOut`, `LimitReached`, `Unsupported` ya da `Other`); `e.code` de o nedenin adını tutar, örneğin `"ENOENT"`.

### httpListen

```saqut signature
Result<HttpServer> httpListen(
    address : string,
    port : int
)
Result<HttpServer> httpListen(
    address : string,
    port : int,
    options : HttpServerOptions
)
```

Bir web sunucusu açar. Hemen dinlemeye başlar ve istekleri arka planda alır; onları
[`accept`](/tr/http/#httpserveraccept) ile alırsınız.

**Parametreler**

- **address** (`string`): dinlenecek sayısal IP adresi. `"127.0.0.1"` yalnız kendi bilgisayarınızı, `"0.0.0.0"` bütün ağı kabul eder. `"localhost"` gibi bir ad kabul edilmez.
- **port** (`int`): 0 ile 65535 arası. `0` verirseniz sistem boş bir port seçer; hangisi olduğunu `server.port` söyler.
- **options** ([`HttpServerOptions`](/tr/http/#httpserveroptions), verilmeyebilir): istemciler için sınırlar. Verilmezse her sınırın varsayılan değeri geçerlidir.

**Dönüş**: bir [`HttpServer`](/tr/http/#httpserver).

**Hatalar**

- Adres sayısal bir IP adresi değilse ya da port 0 ile 65535 dışındaysa.
- Bir `options` alanı en küçük değerinin altındaysa.
- Sistem reddederse, örneğin port zaten kullanılıyorsa.

**Hata tipi**: Hatalı adres, port ya da ayar için `InvalidArgument`; öteki durumlarda sistemin nedeni.

### HttpServerOptions

```saqut signature
struct HttpServerOptions {
    maxBody : opt<int>;
    maxHeaderBytes : opt<int>;
    requestTimeout : opt<int>;
    idleTimeout : opt<int>;
    maxConnections : opt<int>;
    streamBodies : opt<bool>;
}
```

Bir sunucunun sınırları. Her alan verilmeyebilir. Sınırı aşan isteği sunucu kendisi yanıtlar;
istek programınıza hiç ulaşmaz.

**Alanlar**

- **maxBody** (`opt<int>`, varsayılan 1 MiB, en az 0): istek gövdesinin bayt sayısı, `streamBodies` açıkken de. Daha büyüğü 413 durumunu alır.
- **maxHeaderBytes** (`opt<int>`, varsayılan 64 KiB, en az 64): başlık bölümünün bayt sayısı. Daha büyüğü 431 durumunu alır.
- **requestTimeout** (`opt<int>`, varsayılan 30000, en az 1): bir isteğin tamamının gelmesi için milisaniye. Geciken istek 408 durumunu alır. `streamBodies` açıkken gövdenin devamı için en uzun bekleme de budur.
- **idleTimeout** (`opt<int>`, varsayılan 60000, en az 1): bir yanıttan sonra bağlantının kapatılmadan sessiz kalabileceği milisaniye.
- **maxConnections** (`opt<int>`, varsayılan 1024, en az 1): aynı anda açık bağlantı sayısı. Fazla istemci bekler.
- **streamBodies** (`opt<bool>`, varsayılan `false`): `true` ise `accept` gövde gelmeden döner; gövdeyi [`read`](/tr/http/#httpexchangeread) ile okursunuz.

İki sınır değiştirilemez: bir istekte en çok 100 başlık satırı (fazlası 431) ve ilk satırında en
çok 8000 bayt (fazlası 414) olabilir.

### HttpServer

```saqut signature
struct HttpServer {
    id : long;
    port : int;
}
```

Dinleyen sunucu; [`httpListen`](/tr/http/#httplisten) yapar.

**Alanlar**

- **id** (`long`): kütüphanenin bu sunucu için kullandığı sayı. Değiştirmeyin.
- **port** (`int`): sunucunun gerçekte dinlediği port.

#### HttpServer.accept

```saqut signature
Result<opt<HttpExchange>> accept()
```

Herhangi bir istemciden gelecek sıradaki isteği bekler.

**Dönüş**: bir [`HttpExchange`](/tr/http/#httpexchange); sunucu kapatıldıysa `null`.

**Hatalar**: şu an yok. Tipi `Result` olduğu için `catch` yine gereklidir.

Bir isteği yanıtlamak için 60 saniyeniz vardır; sonra bağlantısı kapatılır. İsteği tutan thread
yanıt vermeden panic ile ölürse istemci hemen 500 durumunu alır
([ne olunca ne durur](/tr/what-stops-when/)).

#### HttpServer.close

```saqut signature
void close()
```

Sunucuyu durdurur. Bekleyen `accept`, `null` döndürür. Önceden aldığınız istekleri yine
yanıtlayabilirsiniz.

### HttpExchange

```saqut signature
struct HttpExchange {
    id : long;
    request : HttpRequest;
    address : string;
}
```

Bir istek ve onu yanıtlamanın yolu; [`accept`](/tr/http/#httpserveraccept) yapar. Bir kez
yanıtlanır: `reply`, `replyFile`, `start` ya da `upgrade` ile.

**Alanlar**

- **id** (`long`): kütüphanenin bu istek için kullandığı sayı. Değiştirmeyin.
- **request** ([`HttpRequest`](/tr/http/#httprequest)): istemcinin istediği.
- **address** (`string`): istemcinin sayısal adresi. Araya vekil sunucu varsa onun adresidir.

#### HttpExchange.reply

```saqut signature
Result<void> reply(response : HttpResponse)
```

Yanıtın tamamını gönderir. `Content-Length` ve `Connection` başlıklarını sunucu kendisi yazar.
`HEAD` isteğinde ve 204 ile 304 durumlarında gövde gönderilmez.

**Parametreler**

- **response** ([`HttpResponse`](/tr/http/#httpresponse)): durum, başlıklar ve gövde.

**Hatalar**

- Durum 200 ile 599 dışındaysa.
- Bir başlık adı geçersizse ya da bir değerde satır sonu gibi bir denetim karakteri varsa.
- Başlıklar arasında `Content-Length`, `Connection` ya da `Transfer-Encoding` varsa.
- İstek zaten yanıtlandıysa ya da 60 saniyesi dolduysa.
- Başka bir thread istek gövdesini okuyorsa.
- Yanıt gönderilemezse, örneğin istemci gittiyse.

Durumla ya da bir başlıkla ilgili hatadan sonra istek yine yanıtlanabilir.

**Hata tipi**: İzin verilmeyen durum kodu, başlık ya da uzunluk için `InvalidArgument`, yanıt verilmişse ya da istemci gitmişse `Closed`; öteki durumlarda sistemin nedeni.

#### HttpExchange.read

```saqut signature
Result<byte[]> read(max : int)
```

İstek gövdesinin sıradaki parçasını okur. Yalnız `streamBodies` açık bir sunucuda çalışır; öteki
sunucularda gövde zaten `request.body` içindedir.

**Parametreler**

- **max** (`int`): döndürülecek en çok bayt sayısı, en az 1.

**Dönüş**: baytlar; gövde bittiyse boş dizi.

**Hatalar**

- Verilen `max` 1'den küçükse.
- Sunucuda `streamBodies` açık değilse.
- İstek zaten yanıtlandıysa ya da gövdeyi başka bir thread okuyorsa.
- İstemci, gövde bitmeden göndermeyi bırakır ya da bağlantıyı kapatırsa.
- Gövde geçersizse ya da `maxBody` değerinden büyükse.

**Hata tipi**: Geçersiz `max` ya da `streamBodies` olmaması durumunda `InvalidArgument`, yanıtlanmışsa ya da istemci gitmişse `Closed`; öteki durumlarda sistemin nedeni.

#### HttpExchange.start

```saqut signature
Result<HttpBody> start(
    status : int,
    headers : HttpHeader[]
)
```

Durumu ve başlıkları hemen gönderir, gövdeyi parça parça göndermenizi sağlar. `Content-Length`
başlığı yoksa gövde herhangi bir uzunlukta olabilir. Varsa tam o kadar bayt yazmanız gerekir.

**Parametreler**

- **status** (`int`): 200 ile 599 arası.
- **headers** (`HttpHeader[]`): yanıt başlıkları. `Connection` ve `Transfer-Encoding` verilemez.

**Dönüş**: bir [`HttpBody`](/tr/http/#httpbody).

**Hatalar**

- Durum ya da bir başlık geçersizse ([`reply`](/tr/http/#httpexchangereply) gibi) ya da `Content-Length` bir sayı değilse. İstek yine yanıtlanabilir.
- İstek zaten yanıtlandıysa ya da başka bir thread istek gövdesini okuyorsa.
- Başlıklar gönderilemezse.

**Hata tipi**: İzin verilmeyen durum kodu, başlık ya da uzunluk için `InvalidArgument`, yanıt verilmişse ya da istemci gitmişse `Closed`; öteki durumlarda sistemin nedeni.

#### HttpExchange.replyFile

```saqut signature
Result<void> replyFile(
    path : string,
    headers : HttpHeader[]
)
Result<void> replyFile(path : string)
```

Yanıt olarak bir dosyayı parça parça gönderir; büyük dosya belleği doldurmaz. `GET` ve `HEAD`
isteklerini yanıtlar; başka bir yöntem 405 durumunu alır. `Range` (206 durumu; dosyanın dışında
bir aralık için 416) ile `ETag` ve `Last-Modified` (istemcide dosya zaten varsa 304 durumu)
işlerini de yapar.

**Parametreler**

- **path** (`string`): dosya. Olduğu gibi kullanılır, bu yüzden onu doğrudan istekten kurmayın; [`fileResponse`](/tr/http/#fileresponse) yolu sizin için denetler.
- **headers** (`HttpHeader[]`, verilmeyebilir): eklenecek başlıklar. Buradaki `Content-Type`, dosya uzantısından alınanın yerine geçer. `Content-Length` vermeyin.

**Hatalar**

- Verilen `path` bir dosya değilse ya da dosya okunamazsa. Yol bir dosya değilse istek yine yanıtlanabilir.
- Bir başlık geçersizse.
- İstek zaten yanıtlandıysa ya da istemci gittiyse.

**Hata tipi**: Yolda dosya yoksa `NotFound`; yol bir dosya değilse ya da durum kodu veya başlığa izin verilmiyorsa `InvalidArgument`; öteki durumlarda sistemin nedeni.

#### HttpExchange.upgrade

```saqut signature
Result<Connection> upgrade(
    headers : HttpHeader[]
)
```

`101 Switching Protocols` yanıtını verir ve bağlantıyı size devreder. `Connection: Upgrade`
başlığını kütüphane yazar.

**Parametreler**

- **headers** (`HttpHeader[]`): yanıt başlıkları; aralarında `Upgrade` olmalı.

**Dönüş**: bir [`net`](/tr/net/) `Connection`. Okumak, yazmak ve kapatmak size düşer.

**Hatalar**

- İstekte hem `Upgrade` hem `Connection: upgrade` yoksa. İstek yine yanıtlanabilir.
- Bir başlık geçersizse.
- İstemci yanıttan önce veri gönderdiyse.
- İstek zaten yanıtlandıysa ya da istemci gittiyse.

**Hata tipi**: İstek bunu istemiyorsa `InvalidData`; öteki durumlarda sistemin nedeni.

### HttpBody

```saqut signature
struct HttpBody {
    id : long;
}
```

[`start`](/tr/http/#httpexchangestart) ile başlayan bir yanıtın gövdesi. 60 saniye hiçbir şey
yazılmazsa bağlantı kapatılır.

**Alanlar**

- **id** (`long`): kütüphanenin bu gövde için kullandığı sayı. Değiştirmeyin.

#### HttpBody.write

```saqut signature
Result<void> write(data : byte[])
```

Gövdenin bir parçasını hemen gönderir. İstemci veriyi almadıkça bekler. `HEAD` isteğinden sonra
hiçbir şey gönderilmez.

**Parametreler**

- **data** (`byte[]`): gönderilecek baytlar.

**Hatalar**

- İstemci gittiyse.
- Gövde kapalıysa ya da 60 saniyesi dolduysa.
- Parçalar bildirilen `Content-Length` değerini aşıyorsa.
- Durum gövdesi olmayan 204 ya da 304 ise.
- Gövdeyi başka bir thread yazıyorsa.

**Hata tipi**: Bildirilen uzunluktan fazlası için `InvalidArgument`, gövde kapalıysa ya da istemci gitmişse `Closed`; öteki durumlarda sistemin nedeni.

#### HttpBody.close

```saqut signature
Result<void> close()
```

Gövdeyi bitirir. Her zaman çağırın.

**Hatalar**

- Bildirilen `Content-Length` değerinden az bayt yazıldıysa; bağlantı kapatılır.
- Gövde zaten kapalıysa ya da başka bir thread yazıyorsa.
- Son parça gönderilemezse, örneğin istemci gittiyse.

**Hata tipi**: Zaten kapalıysa ya da istemci gitmişse `Closed`; öteki durumlarda sistemin nedeni.

### HttpRequest

```saqut signature
struct HttpRequest {
    method : string;
    path : string;
    query : string;
    headers : HttpHeader[];
    body : byte[];
}
```

Sunucunun denetimlerinden geçmiş bir istek.

**Alanlar**

- **method** (`string`): örneğin `"GET"` ya da `"POST"`.
- **path** (`string`): adresin yol kısmı, yüzde kodlaması çözülmüş. İçinde `..` parçası olmaz.
- **query** (`string`): `?` işaretinden sonrası, istemcinin gönderdiği gibi, `?` olmadan.
- **headers** (`HttpHeader[]`): başlıklar; adları küçük harflidir.
- **body** (`byte[]`): içerik. `streamBodies` açık bir sunucuda boştur.

#### HttpRequest.queryPairs

```saqut signature
QueryPair[] queryPairs()
```

`query` değerini böler ve çözer. `+` boşluk olur.

**Dönüş**: [url](/tr/url/) modülünün `QueryPair` (`name`, `value`) dizisi. `=` olmayan adın değeri boştur.

#### HttpRequest.formPairs

```saqut signature
Result<QueryPair[]> formPairs()
```

Basit bir tarayıcı formunun gövdesini çözer.

**Dönüş**: [url](/tr/url/) modülünün `QueryPair` (`name`, `value`) dizisi.

**Hatalar**: isteğin `Content-Type` değeri `application/x-www-form-urlencoded` değilse.

**Hata tipi**: `InvalidData`.

### HttpResponse

```saqut signature
struct HttpResponse {
    status : int;
    headers : HttpHeader[];
    body : byte[];
}
```

Durum, başlıklar ve gövde. [`reply`](/tr/http/#httpexchangereply) için siz kurarsınız;
[`httpFetch`](/tr/http/#httpfetch) de size bir tane verir.

**Alanlar**

- **status** (`int`): örneğin 200 ya da 404.
- **headers** (`HttpHeader[]`): başlıklar. İstemcinin aldığı yanıtta adları küçük harflidir.
- **body** (`byte[]`): içerik.

### HttpHeader

```saqut signature
struct HttpHeader {
    name : string;
    value : string;
}
```

Bir başlık satırı.

**Alanlar**

- **name** (`string`): örneğin `"Content-Type"`.
- **value** (`string`): adın karşısındaki metin.

### textResponse

```saqut signature
HttpResponse textResponse(
    status : int,
    text : string
)
```

UTF-8 düz metin yanıtı yapar. Durumu denetlemez; onu `reply` denetler.

**Parametreler**

- **status** (`int`): durum sayısı.
- **text** (`string`): gövde.

**Dönüş**: `Content-Type: text/plain; charset=utf-8` başlıklı bir `HttpResponse`.

### headerValue

```saqut signature
opt<string> headerValue(
    headers : HttpHeader[],
    name : string
)
```

Bir başlığı adıyla arar. Büyük ve küçük harf fark etmez.

**Parametreler**

- **headers** (`HttpHeader[]`): içinde arama yapılacak başlıklar.
- **name** (`string`): başlık adı.

**Dönüş**: o addaki ilk başlığın değeri ya da `null`.

### matchPath

```saqut signature
opt<string[]> matchPath(
    pattern : string,
    path : string
)
```

Bir yolu bir kalıpla karşılaştırır. Kalıbın `:` ile başlayan parçası, yolun boş olmayan herhangi
bir parçasıyla eşleşir.

**Parametreler**

- **pattern** (`string`): örneğin `"/users/:id"`.
- **path** (`string`): isteğin yolu.

**Dönüş**: `:adlar`ın yerinde duran yol parçaları, sırayla; yol kalıba uymuyorsa `null`. `"/a"` ile `"/a/"` farklıdır.

### mimeType

```saqut signature
string mimeType(path : string)
```

Dosya adının uzantısından içerik tipini verir.

**Parametreler**

- **path** (`string`): dosya adı ya da yolu.

**Dönüş**: içerik tipi; metin tipleri `; charset=utf-8` ile biter. Bilinmeyen uzantı `application/octet-stream` verir.

### fileResponse

```saqut signature
HttpResponse fileResponse(
    root : string,
    request : HttpRequest
)
```

Bir klasörün altındaki dosyadan yanıt yapar; durağan bir sitenin tamamı için. Klasör kendi
`index.html` dosyasını verir; sonunda `/` olmayan klasör adresi, `/` eklenmiş adrese 301 durumuyla
yönlendirilir. Dosyanın tamamı belleğe okunur. Sembolik bağlar izlenir, klasörün dışına çıksalar
da.

**Parametreler**

- **root** (`string`): klasör. `""` bulunulan klasördür.
- **request** (`HttpRequest`): `path` alanı dosyayı seçer, `method` alanı `GET` ya da `HEAD` olmalıdır.

**Dönüş**: dosyayla 200; dosya yoksa, okunamıyorsa ya da adı `.` ile başlıyorsa 404; başka bir yöntemde 405.

### cookies fonksiyonu

```saqut signature
QueryPair[] cookies(request : HttpRequest)
```

İstemcinin gönderdiği çerezleri okur. Değerler çözülmez; değeri saran tırnaklar kaldırılır.

**Parametreler**

- **request** (`HttpRequest`): istek.

**Dönüş**: [url](/tr/url/) modülünün `QueryPair` (`name`, `value`) dizisi, gönderildiği sırayla.

### CookieOptions

```saqut signature
struct CookieOptions {
    path : opt<string>;
    domain : opt<string>;
    maxAge : opt<int>;
    httpOnly : opt<bool>;
    secure : opt<bool>;
    sameSite : opt<string>;
}
```

Bir çerezin öznitelikleri. Her alan verilmeyebilir; verilmeyen öznitelik yazılmaz.

**Alanlar**

- **path** (`opt<string>`): tarayıcının çerezi göndereceği yollar.
- **domain** (`opt<string>`): tarayıcının çerezi göndereceği alan adları.
- **maxAge** (`opt<int>`): tarayıcının çerezi saklayacağı saniye.
- **httpOnly** (`opt<bool>`, varsayılan `false`): sayfadaki betikler çerezi okuyamaz.
- **secure** (`opt<bool>`, varsayılan `false`): tarayıcı çerezi yalnız HTTPS üzerinden gönderir.
- **sameSite** (`opt<string>`): `"Strict"`, `"Lax"` ya da `"None"`.

### setCookie

```saqut signature
Result<HttpHeader> setCookie(
    name : string,
    value : string,
    options : CookieOptions
)
```

`Set-Cookie` başlığını kurar. Onu bir yanıtın başlıklarına ekleyin.

**Parametreler**

- **name** (`string`): çerezin adı.
- **value** (`string`): değer; boş olabilir.
- **options** (`CookieOptions`): öznitelikler.

**Dönüş**: bir `HttpHeader`.

**Hatalar**

- Ad geçersizse.
- Değerde boşluk, tırnak, virgül, noktalı virgül, ters eğik çizgi, denetim baytı ya da ASCII dışı bir harf varsa. Önce kodlayın.
- Verilen `path` ya da `domain` izin verilmeyen bir karakter içeriyorsa.
- Verilen `sameSite` üç sözcükten biri değilse.

**Hata tipi**: `InvalidArgument`.

### FormPart

```saqut signature
struct FormPart {
    name : string;
    fileName : opt<string>;
    contentType : opt<string>;
    data : byte[];
}
```

`multipart/form-data` gövdesinin bir alanı.

**Alanlar**

- **name** (`string`): form alanının adı.
- **fileName** (`opt<string>`): dosya adı; dosya olmayan alanda `null`.
- **contentType** (`opt<string>`): parçanın içerik tipi ya da `null`.
- **data** (`byte[]`): içerik.

### parseMultipart

```saqut signature
Result<FormPart[]> parseMultipart(
    request : HttpRequest
)
```

Dosya alanı olan bir formun gövdesini parçalara böler. `request.body` üzerinde çalışır;
`streamBodies` açık bir sunucuda önce gövdeyi okuyup oraya koyun.

**Parametreler**

- **request** (`HttpRequest`): istek.

**Dönüş**: [`FormPart`](/tr/http/#formpart) dizisi, en çok 1000 parça.

**Hatalar**

- İsteğin `Content-Type` değeri `multipart/form-data` değilse ya da sınır metni (boundary) yoksa veya 70 bayttan uzunsa.
- Gövde yarıda kesilmişse ya da bozuksa.
- 1000'den çok parça varsa ya da bir parçanın başlıkları 8192 bayttan uzunsa.

**Hata tipi**: `InvalidData`.

### HttpFetch struct

```saqut signature
struct HttpFetch {
    url : string;
    method : opt<string>;
    headers : opt<HttpHeader[]>;
    body : opt<byte[]>;
    timeout : opt<int>;
    maxRedirects : opt<int>;
    maxBody : opt<int>;
}
```

İstemcinin ne isteyeceği. Yalnız `url` gereklidir.

**Alanlar**

- **url** (`string`): bir `http://` adresi.
- **method** (`opt<string>`, varsayılan `"GET"`): yöntem. `CONNECT` kullanılamaz.
- **headers** (`opt<HttpHeader[]>`, varsayılan yok): gönderilecek başlıklar. `Host`, `Content-Length`, `Connection`, `Transfer-Encoding`, `Upgrade` ve `Expect` başlıklarını kütüphane yazar; bunlar verilemez.
- **body** (`opt<byte[]>`, varsayılan boş): gönderilecek içerik.
- **timeout** (`opt<int>`, varsayılan 30000): milisaniye, 0'dan büyük.
- **maxRedirects** (`opt<int>`, varsayılan 5): kaç yönlendirmenin izleneceği, 0 ya da daha çok. `0` verilirse yönlendirmenin kendisi döner.
- **maxBody** (`opt<int>`, varsayılan 16 MiB, en az 0): `httpFetch`'in toplayacağı en büyük gövde. `httpOpen` bunu kullanmaz.

### httpGet

```saqut signature
Result<HttpResponse> httpGet(url : string)
```

Bir adresi `GET` ile getirir. Yalnız `url` verilmiş bir `httpFetch`'tir.

**Parametreler**

- **url** (`string`): bir `http://` adresi.

**Dönüş**: bir `HttpResponse`.

**Hatalar**: [`httpFetch`](/tr/http/#httpfetch) ile aynı; ileti `httpFetch` ile başlar.

### httpFetch

```saqut signature
Result<HttpResponse> httpFetch(
    fetch : HttpFetch
)
```

İsteği gönderir ve yanıtın tamamını toplar. 404 gibi bir durum hata değildir. `timeout` hepsinin
toplamını sınırlar.

**Yönlendirme** (redirect), "başka bir adrese bak" diyen yanıttır (301, 302, 303, 307 ya da 308
durumu). İstemci onu izler. 303'ten sonra ve bir `POST` isteğine gelen 301 ya da 302'den sonra
sıradaki istek gövdesiz bir `GET` olur. `Authorization`, `Cookie` ve `Proxy-Authorization`
başka bir makineye ya da porta gönderilmez.

**Parametreler**

- **fetch** (`HttpFetch`): istek.

**Dönüş**: bir `HttpResponse`.

**Hatalar**

- Adres okunamıyorsa, `http://` değilse (HTTPS yoktur) ya da içinde kullanıcı adı veya makine adında `%` varsa.
- Yöntem, bir başlık, `timeout`, `maxRedirects` ya da `maxBody` (eksi) geçersizse.
- Makine bulunamazsa, bağlantı reddedilir ya da koparsa veya yanıt geçerli HTTP değilse.
- Süre dolarsa.
- Yönlendirme sayısı `maxRedirects` değerini aşarsa.
- Gövde `maxBody` değerinden büyükse.

**Hata tipi**: Hatalı metot ya da ayar (örneğin negatif `maxBody`) için `InvalidArgument`, `https://` ve öteki şemalar için `Unsupported`, okunamayan adres için `InvalidData`, bilinmeyen sunucu için `NotFound`, süre dolunca `TimedOut`, çok fazla yönlendirme ya da çok büyük gövde için `LimitReached`; öteki durumlarda sistemin nedeni.

### HttpIncoming

```saqut signature
struct HttpIncoming {
    id : long;
    status : int;
    headers : HttpHeader[];
    url : string;
}
```

Gövdesi henüz okunmamış bir yanıt; [`httpOpen`](/tr/http/#httpopen) yapar.

**Alanlar**

- **id** (`long`): kütüphanenin bu yanıt için kullandığı sayı. Değiştirmeyin.
- **status** (`int`): durum sayısı.
- **headers** (`HttpHeader[]`): başlıklar; adları küçük harflidir.
- **url** (`string`): yönlendirmelerden sonraki adres.

#### HttpIncoming.read

```saqut signature
Result<byte[]> read(max : int)
```

Gövdenin sıradaki parçasını okur.

**Parametreler**

- **max** (`int`): döndürülecek en çok bayt sayısı, en az 1.

**Dönüş**: baytlar; gövde bittiyse boş dizi.

**Hatalar**

- Verilen `max` 1'den küçükse.
- Yanıt kapatılmışsa ya da başka bir thread okuyorsa.
- Bekleme `timeout` süresini aşarsa ya da bağlantı gövde bitmeden koparsa.

**Hata tipi**: Hatalı `max` için `InvalidArgument`, kapalı yanıt için `Closed`, süre içinde bir şey gelmezse `TimedOut`, bozuk yanıt için `InvalidData`; öteki durumlarda sistemin nedeni.

#### HttpIncoming.close

```saqut signature
void close()
```

Yanıtı bitirir. Gövdesi sonuna kadar okunmamış bir bağlantı kapatılır.

### httpOpen

```saqut signature
Result<HttpIncoming> httpOpen(
    fetch : HttpFetch
)
```

İsteği gönderir ve yanıtın başlıkları gelir gelmez döner. Büyük indirmeler için kullanın.
Yönlendirmeler `httpFetch` gibi izlenir. `timeout`, başlıkları beklemeyi ve sonra her `read`
çağrısını ayrı ayrı sınırlar. Açtığınızı kapatın.

**Parametreler**

- **fetch** (`HttpFetch`): istek.

**Dönüş**: bir [`HttpIncoming`](/tr/http/#httpincoming).

**Hatalar**: gövdenin `maxBody`'den büyük olması dışında [`httpFetch`](/tr/http/#httpfetch) ile aynı.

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

- `httpListen(address, port)` sunucuyu açar ([başvuru](/tr/http/#httplisten)).
- `server.accept()` sıradaki isteği bekler. `null` verdiğinde döngü biter ([başvuru](/tr/http/#httpserveraccept)).
- `exchange.request` istenen şeydir; `exchange.reply(...)` yanıtlar ([başvuru](/tr/http/#httpexchange)).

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

Örnek, [`HttpRequest`](/tr/http/#httprequest) alanlarıyla birlikte [`textResponse`](/tr/http/#textresponse), [`headerValue`](/tr/http/#headervalue) ve [`matchPath`](/tr/http/#matchpath) kullanır.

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

[`HttpResponse`](/tr/http/#httpresponse) bir [struct](/tr/structs/) olduğu için, burada yapıldığı gibi kendiniz de kurabilirsiniz.

## Dosyalar

Dosya göndermenin iki yolu vardır. [`fileResponse`](/tr/http/#fileresponse) bir klasörün tamamını sunar; [`replyFile`](/tr/http/#httpexchangereplyfile) tek bir dosyayı parça parça gönderir.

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

`fileResponse` ve `replyFile` içerik tipini seçmek için [`mimeType`](/tr/http/#mimetype) kullanır.

## Formlar

Tarayıcı basit bir formu `application/x-www-form-urlencoded` olarak gönderir. İsteğin iki metodu onu çözer: [`formPairs`](/tr/http/#httprequestformpairs) gövdeyi, [`queryPairs`](/tr/http/#httprequestquerypairs) adresin `?` sonrasını okur.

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

[`cookies`](/tr/http/#cookies-fonksiyonu) onları okur; [`setCookie`](/tr/http/#setcookie) başlığı [`CookieOptions`](/tr/http/#cookieoptions) öznitelikleriyle kurar.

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

Dosya alanı olan form `multipart/form-data` gönderir. [`parseMultipart`](/tr/http/#parsemultipart) onu [`FormPart`](/tr/http/#formpart) değerlerine böler.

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

[`start`](/tr/http/#httpexchangestart) durum ve başlıkları hemen gönderir ve bir [`HttpBody`](/tr/http/#httpbody) döndürür. Sonra [`write`](/tr/http/#httpbodywrite) bir parça gönderir, [`close`](/tr/http/#httpbodyclose) bitirir. Canlı güncellemeler için uygundur.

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

`httpListen`'in makul sınırları vardır. Değiştirmek için bir [`HttpServerOptions`](/tr/http/#httpserveroptions) verin. Bu örnek `maxBody` değerini düşürür ve gövdeyi parça parça okur.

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

WebSocket gibi bazı protokoller HTTP isteği olarak başlar, sonra bağlantıyı kendi mesajları için kullanır. [`upgrade`](/tr/http/#httpexchangeupgrade) `101 Switching Protocols` yanıtını verir ve bir [`net`](/tr/net/) `Connection`'ı döndürür. Kütüphane yalnız bağlantıyı verir, WebSocket'in kendisini değil.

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

[`httpGet`](/tr/http/#httpget) bir adresi getirir, [`httpFetch`](/tr/http/#httpfetch) bir [`HttpFetch`](/tr/http/#httpfetch-struct) ile anlatılan herhangi bir isteği gönderir, [`httpOpen`](/tr/http/#httpopen) ise büyük indirmeler için gövdesini parça parça okuduğunuz bir [`HttpIncoming`](/tr/http/#httpincoming) verir. `httpOpen` örneği yukarıda "Parça parça yanıt" bölümündedir.

404 gibi bir durum hata değildir; `response.status` değerine bakın.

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
