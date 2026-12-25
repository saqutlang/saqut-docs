---
title: "terminal"
description: "Uçbirimi sorgulayın, tuş basışlarını okuyun, pencere boyutunu öğrenin."
---

**Uçbirim** (terminal), komut yazdığınız metin penceresidir. `terminal` modülü onunla ilgili sorular sorar.

- `bool isTTY()`<br />standart çıktı bir uçbirimse true; dosya ya da boruysa false
- `bool isErrorTTY()`<br />aynısı standart hata için

Dosyaya yazılırken anlamsız olan süslemeleri yazıp yazmamaya karar vermeye yarar.

```saqut title="use.sqt"
import { isTTY } from "terminal";

int main() {
    if (isTTY()) {
        print("running in a terminal");
    } else {
        print("output is redirected");
    }
    return 0;
}
```

```text output
output is redirected
```

Bu, çıktı bir dosyaya ya da başka bir programa giderken görülen sonuçtur: `saqut run use.sqt > out.txt` gibi. Doğrudan uçbirimde çalıştırınca `running in a terminal` yazar.

```saqut title="errtty.sqt"
import { isTTY, isErrorTTY } from "terminal";

int main() {
    print(isTTY().toString());
    print(isErrorTTY().toString());
    return 0;
}
```

```text output
false
false
```

## Tuş basışlarını okuma: ham kip

Uçbirim normalde programınıza Enter'dan sonra bütün bir satır verir ve yazdığınızı gösterir. **Ham kipte** (raw mode) her tuş basışı hemen gelir ve ekranda hiçbir şey görünmez.

- `Result<void> setRaw(on : bool)`<br />ham kipi açar ya da kapatır; standart girdi uçbirim değilse hata

Tuşları [`stdin`](/tr/standard-streams/) modülündeki `read` ile okuyun. Ham kipte:

- Enter 13 baytıdır.
- Ctrl+C 3 baytıdır ve programı bitirmez; kendiniz gözlemelisiniz. Ctrl+Z, Ctrl+\, Ctrl+S ve Ctrl+Q da bayttır.
- Bazı tuşlar birkaç bayttır; yukarı ok 27, 91, 65'tir.

Program nasıl biterse bitsin uçbirim eski ayarına döner (yalnız `kill -9` izlenemez).

Bu program, `q` ya da Ctrl+C'ye basana kadar her tuşun baytlarını yazar. Bir uçbirimde çalıştırın:

```saqut title="keys.sqt"
import { setRaw } from "terminal";
import { read } from "stdin";

Result<void> work() {
    setRaw(true)?;
    print("press keys, q ends");
    while (true) {
        let pressed : byte[] = read(32)?;
        if (pressed.length == 0 || pressed[0] == 113 || pressed[0] == 3) {
            break;
        }
        print(pressed.toString());
    }
    setRaw(false)?;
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
setRaw: standard input is not a terminal
```

Girdi uçbirim değilken çıktı budur. Bir uçbirimde `a`, yukarı ok ve `q` tuşlarına basınca şunu gösterdi:

```text
press keys, q ends
[97]
[27, 91, 65]
```

Depodaki `examples/keys.sqt` bu türden daha uzun bir programdır.

## Pencerenin boyutu

- `struct Size { columns : int; rows : int; }`
- `Result<Size> size()`<br />karakter hücresi cinsinden en ve boy; programın uçbirimi yoksa hata

```saqut title="notty.sqt"
import { setRaw, size, Size } from "terminal";

int main() {
    setRaw(true) catch e {
        print(e.message);
    };
    let window : Size = size() catch e {
        print(e.message);
        return 0;
    };
    print(window.columns);
    return 0;
}
```

```text output
setRaw: standard input is not a terminal
size: standard output, input and error are not terminals
```

Bu, uçbirim olmadan çalıştırıldı. Uçbirimde `window.columns` ve `window.rows` boyutu tutar.
