---
title: "Editör Kurulumu"
description: "saQut için VS Code eklentisi: renklendirme, yazarken hata gösterme, tamamlama ve hata ayıklama."
---

Derleyici deposunda `editors/vscode/` altında bir VS Code eklentisi vardır. Beta aşamasındadır.

## Kurulum

1. [saQut'u](/tr/getting-started/) `./build.sh` ile derleyin.
2. Depo dizininden eklentiyi derleyip kurun. Bu adım `npm` ve ağ bağlantısı ister:

```sh
editors/vscode/build.sh --install
```

3. Depo klasörünü VS Code'da açın, klasöre güvendiğinizi onaylayın ve bir `.sqt` dosyası açın. Eklenti, açılan klasördeki `build/saqut`'u kullanır. Başka bir klasörde saQut yazmak için `saqut.path` ayarına `build/saqut`'un tam yolunu verin.

## Neler yapar

| Özellik | Not |
|---|---|
| Sözdizimi renklendirme | |
| Yazarken hata gösterme | derleyicinin yazdığı iletilerin aynısı, örneğin aşağıdaki |
| Tanıma git, üzerine gelince bilgi, kullanımlar, anahat | |
| Tamamlama | `import` yolunun içinde de |
| Run File | ▷ düğmesi dosyayı kaydedip uçbirimde çalıştırır |
| Hata ayıklama | F5'e basın: kesme noktaları, adım adım ilerleme, değişkenler |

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

`saQut: Run File` ve `saQut: Restart Language Server` komutları komut paletindedir. `saqut`'u yeniden derledikten sonra sunucuyu yeniden başlatın.

Eklenti `saqut lsp` (dil sunucusu) ve `saqut dap` (hata ayıklayıcı) ile konuşur. Yeniden adlandırma ve anlamsal renklendirme yoktur.
