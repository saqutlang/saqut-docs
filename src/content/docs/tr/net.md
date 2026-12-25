---
title: "net"
description: "TCP bağlantısı açın, gelen bağlantıları dinleyin."
---

**TCP**, iki programın ağ üzerinden birbirine bayt akışı göndermesinin yoludur. Bir taraf numaralı bir **port**u **dinler**, öteki ona **bağlanır**. Sonra ikisi de yazar ve okur. Bunu `net` modülü yapar. Web sayfaları için o protokole göre yazılmış [`http`](/tr/http/) modülünü kullanın.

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
- `spawn talk(connection)` her istemciyi kendi [thread](/tr/threads/)'inde işler; yavaş bir istemci ötekileri bekletmez.
- `tcpConnect(host, port, timeout)` bağlanır. Süre milisaniyedir.
- `read(max)` en az bir bayt bekler, en çok `max` verir. Boş dizi karşı tarafın bitirdiği demektir.
- `write(data)` verinin tamamını yazar.
- `close()` bağlantıyı kapatır. Açan kapatır. Thread panic ile ölürse sahip olduğu bağlantılar ve dinleyiciler sizin yerinize kapatılır; normal biten thread hiçbir şeyi kapatmaz. Bkz. [ne olunca ne durur](/tr/what-stops-when/).

## Üyeler

- `Result<Listener> tcpListen(address : string, port : int)`<br />adres sayıdır: `"127.0.0.1"`, `"0.0.0.0"` (tüm IPv4) ya da `"::"` (tüm IPv4 ve IPv6); ad çözülmez
- `Result<Connection> tcpConnect(host : string, port : int, timeout : int)`<br />ad ya da adres; süre ad çözmeyi ve tüm denemeleri kapsar, en az 1
- `Listener` üzerinde `Result<opt<Connection>> accept()`<br />dinleyici kapandıktan sonra `null`
- `Result<byte[]> read(max : int)`, `Result<void> write(data : byte[])`
- `void setTimeout(milliseconds : int)`<br />sonraki `read` ya da `write`'ın en uzun beklemesi; `0` (varsayılan) sonsuza kadar bekler
- `Connection` ya da `Listener` üzerinde `void close()`
- `Result<string> localAddress()`<br />bu uçtaki adres
- `Result<string[]> lookup(name : string)`<br />bir sunucu adının sayısal adresleri; en çok 30 saniye bekler

`Connection`; `id`, `remoteAddress` ve `remotePort` alanlı bir [struct](/tr/structs/)'tır. `Listener`'da `id` ve `port` vardır.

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
