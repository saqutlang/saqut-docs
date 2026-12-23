---
title: Kurulum
description: saQut 2'yi Linux x86-64 için indirin, açın ve ilk programınızı çalıştırın.
---

saQut 2 tek bir arşivdir: indirirsiniz, açarsınız, hazırdır. Derleyici, bağlayıcı ya da LLVM kurmanız gerekmez.

:::caution
Bu bir alfa sürümüdür. Dil, sürümler arasında değişebilir.
:::

Linux x86-64 bir bilgisayar ve glibc 2.35 ya da yenisi gerekir. Ubuntu 22.04, Debian 12 ve daha yenilerinde vardır; sizdekini `ldd --version` yazar.

## 1. İndirin ve açın

```sh
mkdir -p ~/.local/share ~/.local/bin
cd ~/.local/share
curl -LO https://github.com/saqutlang/saqut/releases/download/v2.0.0-alpha.1/saqut-2.0.0-alpha.1-linux-x86_64.tar.gz
tar -xzf saqut-2.0.0-alpha.1-linux-x86_64.tar.gz
```

## 2. `saqut`'u komut yapın

```sh
ln -sfn ~/.local/share/saqut-2.0.0-alpha.1-linux-x86_64/bin/saqut ~/.local/bin/saqut
saqut --version
```

Çıktısı şudur:

```text
saqut 2.0.0-alpha.1
```

Uçbirim `saqut: command not found` derse `~/.local/bin` henüz `PATH` içinde değildir. Ekleyin ve yeni bir uçbirim açın:

```sh
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.profile
```

Çoğu sistemde `~/.profile` oturum açılırken okunur; yeni uçbirim yetmezse oturumu kapatıp açın.

## 3. VS Code

Eklenti de arşivin içindedir:

```sh
code --install-extension ~/.local/share/saqut-2.0.0-alpha.1-linux-x86_64/saqut-lang-*.vsix
```

Herhangi bir klasörü açıp bir `.sqt` dosyası oluşturun. Sağ üstteki ▷ düğmesi dosyayı çalıştırır, **F5** hata ayıklar. Gerisi [editör kurulumunda](/tr/editor-setup/).

## saQut'u kaldırmak

```sh
rm -r ~/.local/share/saqut-2.0.0-alpha.1-linux-x86_64 ~/.local/bin/saqut
```

## Kaynaktan derlemek

Bu yalnız derleyicinin kendisi üzerinde çalışacaksanız gerekir. [docs/BUILD.md](https://github.com/saqutlang/saqut/blob/v2/docs/BUILD.md) anlatır; LLVM de derlendiği için uzun sürer.

Sırada: [ilk programınız](/tr/hello-world/).
