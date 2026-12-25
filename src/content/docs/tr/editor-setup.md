---
title: "Editör Kurulumu"
description: "saQut için VS Code eklentisi: renklendirme, yazarken hata gösterme, tamamlama ve hata ayıklama."
---

saQut bir VS Code eklentisiyle gelir. Beta aşamasındadır.

## Kurulum

1. [saQut'u kurun](/tr/getting-started/).
2. Eklentiyi açtığınız arşivden (ya da [yayınlar sayfasındaki](https://github.com/saqutlang/saqut/releases) `.vsix` dosyasından) kurun:

```sh
code --install-extension saqut-lang-*.vsix
```

3. VS Code'da bir klasör açın, klasöre güvendiğinizi onaylayın ve bir `.sqt` dosyası açın. Eklenti `saqut`'u `PATH` içinde arar. Başka bir yerdeyse `saqut.path` ayarına tam yolunu yazın.

## Neler yapar

| Özellik | Not |
|---|---|
| Sözdizimi renklendirme | |
| Yazarken hata gösterme | derleyicinin yazdığı iletilerin aynısı, örneğin aşağıdaki |
| Tanıma git, üzerine gelince bilgi, kullanımlar, anahat | |
| Tamamlama | `import` yolunun içinde de |
| Otomatik import | başka modüldeki bir adı seçince `import` satırı eklenir |
| Parametre gösterme | çağrı yazarken parametreleri gösterir |
| Hızlı düzeltme | eksik `import` satırını yazar |
| Run File | ▷ düğmesi dosyayı kaydedip uçbirimde çalıştırır |
| Hata ayıklama | F5'e basın: kesme noktaları, adım adım ilerleme, değişkenler |

### Otomatik import

Bir fonksiyonun içinde `readF` yazın. Listede `readFile` çıkar; Enter'a basın. Ad tamamlanır ve dosyanın başına şu satır eklenir:

```saqut fragment
import { readFile } from "fs";
```

Standart modüllerde ve kendi dosyalarınızın `export` edilen adlarında çalışır.

Bir adı içe aktarmadan yazdıysanız hata `import it: import { ... } from "...";` der (bunu içe aktar). İmleci üstüne getirip Ctrl+. ile hızlı düzeltmeyi seçin.

### Parametre gösterme

`readFile(` yazın; küçük bir kutu parametreleri ve dönüş tipini gösterir. Virgül yazdıkça sıradaki parametreyi işaretler.

### Notlarınız editörde

Bir fonksiyonun ne yaptığını hemen üstüne bir yorumla yazın. Editör bu metni adın üzerine gelince, tamamlama listesinde ve parametre gösterirken gösterir. `//` satırları, `/* ... */` ve `/** ... */` olur.

```saqut title="doc.sqt"
/** Adds the tax to a price. */
int withTax(price : int) {
    return price + price / 10;
}

int main() {
    print(withTax(200));
    return 0;
}
```

```text output
220
```

`@param` gibi etiketler yazdığınız gibi gösterilir.

### Kullanımları bul

İmleci bir adın, örneğin `area` adlı bir fonksiyonun üstüne getirin ve Shift+F12'ye basın. Liste adın kullanıldığı yerleri gösterir: açtığınız klasörün öteki dosyaları da, editörde açık olmasalar bile, listeye girer.

### Hatalar

```saqut title="bug.sqt"
int main() {
    let total : int = "ten";
    return 0;
}
```

```text error
bug.sqt:2:23: error: cannot initialize int variable `total` with string [TypeMismatch]
hint: convert explicitly with `as`
```

`saQut: Run File` ve `saQut: Restart Language Server` komutları komut paletindedir. `saqut`'u güncelledikten sonra sunucuyu yeniden başlatın.

Eklenti `saqut lsp` (dil sunucusu) ve `saqut dap` (hata ayıklayıcı) ile konuşur. Yeniden adlandırma ve anlamsal renklendirme yoktur.
