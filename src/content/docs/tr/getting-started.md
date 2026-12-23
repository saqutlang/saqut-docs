---
title: Kurulum
description: saQut 2'yi Linux x86-64 üzerinde kaynaktan derleyin ve bir örnek çalıştırın.
---

saQut 2 bugün kaynaktan derlenerek kurulur; hazır paket henüz yok. Dört adım vardır. Uzun süren yalnız üçüncüsüdür ve onu bir kez yaparsınız.

Linux x86-64 bir bilgisayar ve birkaç GB boş disk alanı gerekir.

## 1. Araçları kurun

Ubuntu'da:

```sh
sudo apt-get install git cmake ninja-build python3 g++ zlib1g-dev libzstd-dev libxml2-dev
```

Başka bir dağıtımda aynı araçları kendi paket yöneticinizle kurun: Git, CMake (3.16 ya da yenisi), Ninja, Python 3, C++20 destekleyen bir derleyici ve zlib, zstd, libxml2 geliştirme dosyaları.

## 2. Kodu indirin

```sh
git clone -b v2 https://github.com/saqutlang/saqut.git
cd saqut
```

Sonraki komutların hepsi bu klasörde çalıştırılır.

## 3. LLVM'i derleyin (bir kez)

```sh
scripts/ci/build-llvm.sh
```

saQut makine kodunu LLVM ile üretir. Bu betik LLVM'i indirir, derler ve `llvm-install-shared/` klasörüne koyar. Bilgisayarınıza göre uzun sürebilir.

## 4. saQut'u derleyin

```sh
./build.sh
```

Program `build/saqut` olarak hazırdır. saQut'u güncellemek için `git pull` ve ardından yine `./build.sh` çalıştırın; yalnız değişenler derlenir.

## Sonucu deneyin

Depo dizininden örneklerden birini çalıştırın:

```sh
./build/saqut run examples/threads.sqt
```

Çıktısı şudur:

```text
204
```

Diğer sayfalarda `saqut` bu `build/saqut` programını anlatır. Aynı şekilde
yazabilmek için depo dizininde bir takma ad tanımlayın:

```sh
alias saqut="$PWD/build/saqut"
```

## VS Code

Eklentiyi bir kez kurun (bu adım `npm` ve ağ bağlantısı ister):

```sh
editors/vscode/build.sh --install
```

Sonra depo klasörünü VS Code'da açın, klasöre güvendiğinizi onaylayın ve bir `.sqt` dosyası açın. Sağ üstteki ▷ düğmesi dosyayı çalıştırır. **F5** hata ayıklar: bir satır numarasının soluna tıklayıp kesme noktası koyun, F10 ve F11 ile ilerleyin. Gerisi [editör kurulumunda](/tr/editor-setup/).

LLVM ayarları ve sanitizer derlemeleri için
[docs/BUILD.md](https://github.com/saqutlang/saqut/blob/v2/docs/BUILD.md)
dosyasına bakın.

Sırada: [ilk programınız](/tr/hello-world/).
