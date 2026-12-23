---
title: "Modüller"
description: "Programı dosyalara bölün ve gerekeni içe aktarın."
---

**Modül** bir dosyadır. Programı bölmenizi ve bir dosyadaki adları başka dosyada kullanmanızı sağlar.

İlk dosya, `shop.sqt`:

```saqut title="shop.sqt" module
export struct Item {
    name : string;
    price : int;
}

export const taxPercent = 20;

export int withTax(price : int) {
    return price + price * taxPercent / 100;
}
```

Aynı klasördeki ikinci dosya, çalıştırdığınız dosyadır:

```saqut title="main.sqt"
import { Item, withTax } from "shop.sqt";

int main() {
    let pen : Item = {name = "pen", price = 50};
    print(withTax(pen.price));
    return 0;
}
```

```text output
60
```

## Satır satır

- `export` bir adı diğer dosyalara görünür yapar. Yazılmazsa ad dosyasına özel kalır.
- `import` adları içeri alır: `import { Item, withTax } from "shop.sqt";` nelerin alındığını sayar. Yol, içe aktaran dosyanın klasöründen başlar.

`export` fonksiyon, struct, sınıf, enum, `let` ve `const` önüne yazılır.

## Yeniden adlandırma

```saqut title="greet.sqt" module
export string greet(name : string) {
    return "Hello, " + name;
}
```

```saqut title="alias.sqt"
import { greet as hello } from "greet.sqt";

int main() {
    print(hello("Ada"));
    return 0;
}
```

```text output
Hello, Ada
```

## Standart modüller

saQut ile gelen modüller yol yazılmadan adıyla alınır. `math` içinde `abs`, `min`, `max` ve `sqrt` vardır:

```saqut title="math.sqt"
import { abs, max, sqrt } from "math";

int main() {
    print(abs(-7));
    print(max(3, 9));
    print(sqrt(2.0).toString());
    return 0;
}
```

```text output
7
9
1.4142135623730951
```

## Sık yapılan yanlışlar

`export` edilmemiş bir adı almak:

```saqut title="secret.sqt" module
int hidden() {
    return 1;
}
```

```saqut title="private.sqt"
import { hidden } from "secret.sqt";

int main() {
    return 0;
}
```

```text error
private.sqt:1:10: error: `hidden` is not exported by secret.sqt [InvalidImport]
hint: mark it with `export` in that file
```

Bir adı içe aktarmadan kullanmak. Standart modüller için ileti eklenecek satırı söyler:

```saqut title="nomath.sqt"
int main() {
    print(abs(-7));
    return 0;
}
```

```text error
nomath.sqt:2:11: error: unknown function `abs` [UndefinedFunction]
hint: import it: import { abs } from "math";
```

[Editörde](/tr/editor-setup/) aynı ipucu kendi dosyalarınız için de çıkar; hızlı düzeltme satırı sizin yerinize yazar.

Her şeyi birden içe aktarma yoktur:

```saqut title="star.sqt"
import * from "shop.sqt";

int main() {
    return 0;
}
```

```text error
star.sqt:1:8: error: imported names are written inside `{ ... }`; there is no nameless or star import, found: `*` [InvalidImport]
hint: `import { name, other as alias } from "file.sqt";`
```

Sırada: [thread'ler](/tr/threads/).
