---
title: "net"
description: "TCP bağlantısı açın, gelen bağlantıları dinleyin."
tableOfContents:
  maxHeadingLevel: 4
---

**TCP**, iki programın ağ üzerinden birbirine bayt akışı göndermesinin yoludur. Bir taraf numaralı bir **port**u **dinler**, öteki ona **bağlanır**. Sonra ikisi de yazar ve okur. Bunu `net` modülü yapar. Web sayfaları için o protokole göre yazılmış [`http`](/tr/http/) modülünü kullanın.

## Başvuru

`net` modülünün dışa aktardığı bütün adlar. Metotlar için import gerekmez.

**Hata tipleri**: her giriş [hatasının](/tr/errors/) `type` değerini söyler. "Sistemin nedeni", tipin işletim sisteminin bildirdiği nedene göre seçildiği anlamına gelir (`NotFound`, `AlreadyExists`, `PermissionDenied`, `InvalidArgument`, `Closed`, `ConnectionFailed`, `TimedOut`, `LimitReached`, `Unsupported` ya da `Other`); `e.code` de o nedenin adını tutar, örneğin `"ENOENT"`.

### tcpListen

```saqut signature
Result<Listener> tcpListen(
    address : string,
    port : int
)
```

TCP bağlantılarını dinler.

**Parametreler**

- **address** (`string`): sayısal adres: `"127.0.0.1"` (yalnız bu bilgisayar), `"0.0.0.0"` (bütün IPv4) ya da `"::"` (bütün IPv4 ve IPv6). Ad çözülmez
- **port** (`int`): 0 ile 65535 arası; `0` verilirse sistem boş bir port seçer

**Dönüş**: bir [`Listener`](/tr/net/#listener).

**Hatalar**

- Adres sayısal değilse ya da port aralık dışındaysa.
- Sistem reddederse, örneğin port kullanımdaysa.

**Hata tipi**: Hatalı adres, port ya da ayar için `InvalidArgument`, adresi olmayan ad için `NotFound`; öteki durumlarda sistemin nedeni.

### tcpConnect

```saqut signature
Result<Connection> tcpConnect(
    host : string,
    port : int,
    timeout : int
)
```

Başka bir programa bağlanır. Bir adın adresleri sırayla denenir.

**Parametreler**

- **host** (`string`): makine adı ya da sayısal adres
- **port** (`int`): 1 ile 65535 arası
- **timeout** (`int`): ad çözme ve bütün denemeler için toplam en çok milisaniye, en az 1

**Dönüş**: bir [`Connection`](/tr/net/#connection).

**Hatalar**

- Makine adı, port ya da süre geçersizse veya adın adresi yoksa.
- Orada dinleyen yoksa (bağlantı reddedilir) ya da süre dolarsa.

**Hata tipi**: Hatalı adres, port ya da ayar için `InvalidArgument`, adresi olmayan ad için `NotFound`; öteki durumlarda sistemin nedeni.

### Listener

```saqut signature
struct Listener {
    id : long;
    port : int;
}
```

Dinleyen bir soket; [`tcpListen`](/tr/net/#tcplisten) yapar.

**Alanlar**

- **id** (`long`): kütüphanenin dinleyici için kullandığı sayı; değiştirmeyin
- **port** (`int`): gerçekte dinlediği port

#### Listener.accept

```saqut signature
Result<opt<Connection>> accept()
```

Sıradaki istemciyi bekler.

**Dönüş**: bir [`Connection`](/tr/net/#connection); dinleyici kapatıldıysa `null`.

**Hatalar**: Sistem bağlantıyı alamazsa.

**Hata tipi**: Sistemin nedeni.

#### Listener.close

```saqut signature
void close()
```

Dinlemeyi bırakır. Bekleyen `accept`, `null` verir. Açık bağlantılar sürer.

### Connection

```saqut signature
struct Connection {
    id : long;
    remoteAddress : string;
    remotePort : int;
}
```

Bir TCP bağlantısı; [`tcpConnect`](/tr/net/#tcpconnect) ya da [`Listener.accept`](/tr/net/#listeneraccept) yapar. İşiniz bitince kapatın.

**Alanlar**

- **id** (`long`): kütüphanenin bağlantı için kullandığı sayı; değiştirmeyin
- **remoteAddress** (`string`): karşı tarafın sayısal adresi
- **remotePort** (`int`): karşı tarafın portu

#### Connection.read

```saqut signature
Result<byte[]> read(max : int)
```

En az bir bayt bekler ve geleni okur.

**Parametreler**

- **max** (`int`): döndürülecek en çok bayt sayısı, en az 1

**Dönüş**: baytlar; karşı taraf bitirdiyse boş dizi.

**Hatalar**

- Verilen `max` 1'den küçükse ya da süre sınırı eksiyse.
- [`Connection.setTimeout`](/tr/net/#connectionsettimeout) ile verilen süre dolarsa. Bağlantı açık kalır.
- Bağlantı kapalıysa ya da koptuysa.

**Hata tipi**: Süre dolunca `TimedOut`, kapalı bağlantı için `Closed`; öteki durumlarda sistemin nedeni.

#### Connection.write

```saqut signature
Result<void> write(data : byte[])
```

Verinin tamamını yazar; karşı taraf almadıkça bekler. Aynı anda iki yazma sırayla yapılır.

**Parametreler**

- **data** (`byte[]`): gönderilecek baytlar

**Hatalar**: Bağlantı kapalıysa, koparsa ya da süre dolarsa. Böyle bir hatadan sonra bağlantı kapatılır, çünkü ne kadarının gittiği bilinmez.

**Hata tipi**: Süre dolunca `TimedOut`, kapalı bağlantı için `Closed`; öteki durumlarda sistemin nedeni.

#### Connection.setTimeout

```saqut signature
void setTimeout(milliseconds : int)
```

Sonraki `read` ya da `write` çağrısının hiç ilerlemeden en çok ne kadar bekleyeceğini ayarlar.

**Parametreler**

- **milliseconds** (`int`): sınır; varsayılan `0` sonsuza kadar bekler. Eksi değer `read` ve `write` çağrılarını hataya düşürür

#### Connection.close

```saqut signature
void close()
```

Bağlantıyı kapatır. `read` ya da `write` içinde bekleyen thread hata alarak uyanır. İkinci kez kapatmak bir şey yapmaz.

#### Connection.localAddress

```saqut signature
Result<string> localAddress()
```

Sizin tarafınızdaki adresi sorar.

**Dönüş**: bağlantının bu ucunun sayısal adresi.

**Hatalar**: Bağlantı kapalıysa.

**Hata tipi**: `Closed`.

### lookup

```saqut signature
Result<string[]> lookup(name : string)
```

Bir makine adının sayısal adreslerini bulur. En çok 30 saniye bekler.

**Parametreler**

- **name** (`string`): makine adı; sayısal adres kendisini verir

**Dönüş**: adresler, sistemin sırasıyla, yinelemesiz.

**Hatalar**: Ad geçersizse, adresi yoksa ya da süre dolarsa.

**Hata tipi**: Adresi olmayan ad için `NotFound`, süre dolunca `TimedOut`; öteki durumlarda sistemin nedeni.

## İlk örnek

Bu program, aldığını geri gönderen bir sunucu (*echo*, yankı sunucusu) ile bir istemciyi tek dosyada barındırır:

```saqut title="echo.sqt"
import { tcpListen, tcpConnect, Listener, Connection } from "net";

void talk(connection : Connection) {
    while (true) {
        let data : byte[] = connection.read(1024) catch e {
            print(e.message);
            break;
        };
        if (data.isEmpty()) {
            break;
        }
        connection.write(data) catch e {
            print(e.message);
            break;
        };
    }
    connection.close();
}

void serve(server : Listener) {
    while (true) {
        let connection : Connection = server.accept() catch e {
            print(e.message);
            return;
        } else {
            break;
        };
        spawn talk(connection);
    }
}

Result<void> run() {
    let server : Listener = tcpListen("127.0.0.1", 0)?;
    spawn serve(copy server);

    let client : Connection = tcpConnect("127.0.0.1", server.port, 5000)?;
    client.write("hello" as byte[])?;
    let answer : byte[] = client.read(1024)?;
    print(answer as string);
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
hello
```

## Satır satır

- `tcpListen("127.0.0.1", 0)` yalnız bu bilgisayarda dinler. Port `0` sisteme boş bir port seçtirir, hangisi olduğunu `server.port` söyler.
- `server.accept()` bir istemci bekler. Dinleyici kapatılınca `null` verir, döngü biter.
- `spawn talk(connection)` her istemciyi kendi [thread](/tr/threads/)'inde karşılar; böylece yavaş bir istemci ötekileri bekletmez.
- `tcpConnect(host, port, timeout)` bağlanır. Süre milisaniyedir.
- `read(max)` en az bir bayt bekler, en çok `max` verir. Boş dizi karşı tarafın bitirdiği demektir.
- `write(data)` verinin tamamını yazar.
- `close()` bağlantıyı kapatır. Açan kapatır. Thread panic ile ölürse sahip olduğu bağlantılar ve dinleyiciler sizin yerinize kapatılır; normal biten thread hiçbir şeyi kapatmaz. Bkz. [ne olunca ne durur](/tr/what-stops-when/).

## Üyeler

Başvuruda: [`tcpListen`](/tr/net/#tcplisten), [`tcpConnect`](/tr/net/#tcpconnect).
- `Listener` üzerinde `Result<opt<Connection>> accept()`<br />dinleyici kapandıktan sonra `null`
Başvuruda: [`Connection.read`](/tr/net/#connectionread), [`Connection.write`](/tr/net/#connectionwrite), [`Connection.setTimeout`](/tr/net/#connectionsettimeout).
- `Connection` ya da `Listener` üzerinde `void close()`
Başvuruda: [`Connection.localAddress`](/tr/net/#connectionlocaladdress), [`lookup`](/tr/net/#lookup).

Baytlar yazma sayısıyla uyuşmayan parçalar halinde gelebilir. Mesajlarınızın bir şekli varsa (örneğin satırlar), tamamı gelene kadar parçaları biriktirin.

## Bağlantının sonu

Karşı taraf kapatınca `read` boş dizi verir. Dinleyiciniz kapandıktan sonra `accept` `null` verir.

```saqut title="end.sqt"
import { tcpListen, tcpConnect, Listener, Connection } from "net";

Result<void> run() {
    let server : Listener = tcpListen("127.0.0.1", 0)?;
    let client : Connection = tcpConnect("127.0.0.1", server.port, 5000)?;
    let accepted : Connection = server.accept()? else {
        return;
    };

    client.write("bye" as byte[])?;
    client.close();

    while (true) {
        let data : byte[] = accepted.read(2)?;
        if (data.isEmpty()) {
            print("the other side has finished");
            break;
        }
        print(data as string);
    }
    accepted.close();
    server.close();
    print(server.accept()? == null);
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
by
e
the other side has finished
true
```

## Süreler

Süresiz bir okuma sonsuza kadar bekleyebilir. Süresi dolan okuma hata döner, bağlantı açık kalır. İki kez kapatmak bir şey yapmaz; kapalı bağlantıya yazmak hatadır. Kapatmak, bağlantıda bekleyen thread'leri de bir hatayla uyandırır.

```saqut title="timeout.sqt"
import { tcpListen, tcpConnect, Listener, Connection } from "net";

Result<void> run() {
    let server : Listener = tcpListen("127.0.0.1", 0)?;
    let client : Connection = tcpConnect("127.0.0.1", server.port, 5000)?;

    client.setTimeout(200);
    let data : byte[] = client.read(100) catch e {
        print(e.message);
        yield [];
    };
    print("still open, read " + data.length.toString() + " bytes");

    client.close();
    client.close();
    client.write("late" as byte[]) catch e {
        print(e.message);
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
read: timed out
still open, read 0 bytes
write: the connection is closed
```

## Adresler

```saqut title="address.sqt"
import { tcpListen, tcpConnect, lookup, Listener, Connection } from "net";

Result<void> run() {
    let server : Listener = tcpListen("127.0.0.1", 0)?;
    let client : Connection = tcpConnect("localhost", server.port, 5000)?;
    let accepted : Connection = server.accept()? else {
        return;
    };

    print(client.remoteAddress);
    print(client.localAddress()?);
    print(accepted.remoteAddress);
    print(client.remotePort == server.port);
    print(accepted.remotePort > 0);
    print(lookup("127.0.0.1")?);
    print(lookup("localhost")?.contains("127.0.0.1"));

    accepted.close();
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
127.0.0.1
127.0.0.1
127.0.0.1
true
true
["127.0.0.1"]
true
```

`lookup` adresleri sistemin sırasıyla, tekrarsız verir. Bir adın birkaç adresi olabilir.

`saqut run --debug` kapatılmayan bağlantıları bildirir.

## Sık yapılan yanlış

`tcpListen`'e ad vermek ya da kimsenin dinlemediği bir porta bağlanmak:

```saqut title="neterrors.sqt"
import { tcpListen, tcpConnect, lookup, Listener, Connection } from "net";

int main() {
    let connection : Connection = tcpConnect("127.0.0.1", 1, 1000) catch e {
        print(e.message);
        yield {id = 0, remoteAddress = "", remotePort = 0};
    };
    let server : Listener = tcpListen("localhost", 8080) catch e {
        print(e.message);
        yield {id = 0, port = 0};
    };
    return 0;
}
```

```text output
tcpConnect "127.0.0.1": Connection refused
tcpListen "localhost": not a numeric IP address
```

## Alıştırma

Her istemciye kendi mesajını büyük harflerle geri gönderen bir sunucu yazın.

<details>
<summary>Cevap</summary>

```saqut title="upper.sqt"
import { tcpListen, tcpConnect, Listener, Connection } from "net";

void talk(connection : Connection) {
    while (true) {
        let data : byte[] = connection.read(1024) catch e {
            print(e.message);
            break;
        };
        if (data.isEmpty()) {
            break;
        }
        connection.write((data as string).toUpper() as byte[]) catch e {
            print(e.message);
            break;
        };
    }
    connection.close();
}

void serve(server : Listener) {
    while (true) {
        let connection : Connection = server.accept() catch e {
            print(e.message);
            return;
        } else {
            break;
        };
        spawn talk(connection);
    }
}

Result<void> run() {
    let server : Listener = tcpListen("127.0.0.1", 0)?;
    spawn serve(copy server);

    let client : Connection = tcpConnect("127.0.0.1", server.port, 5000)?;
    client.write("hello" as byte[])?;
    let answer : byte[] = client.read(1024)?;
    print(answer as string);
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
HELLO
```

</details>

Sırada: [url](/tr/url/).
