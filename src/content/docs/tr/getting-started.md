---
title: Kurulum
description: saQut 2'yi Linux x86-64 üzerinde kaynaktan derleyin ve bir örnek çalıştırın.
---

saQut 2 için henüz hazır paket yok, bu yüzden kaynaktan derlemeniz gerekiyor.

## Gereksinimler

- Linux x86-64
- Git
- CMake 3.16 ya da daha yeni
- Ninja
- Python 3
- C++20 destekleyen bir derleyici
- zlib, zstd ve libxml2 geliştirme dosyaları

Ubuntu'da:

```sh
sudo apt-get install ninja-build zlib1g-dev libzstd-dev libxml2-dev
```

## Derleme

```sh
git clone -b v2 https://github.com/saqutlang/saqut.git
cd saqut

scripts/ci/build-llvm.sh

cmake -S . -B build -G Ninja -DCMAKE_BUILD_TYPE=Release
cmake --build build
```

`scripts/ci/build-llvm.sh` yalnız bir kez gerekir. LLVM'i indirir ve deponun
içindeki `llvm-install-shared/` dizinine derler. Bu uzun sürer ve çok disk alanı
ister. Son iki komut saQut'un kendisini derler.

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

LLVM ayarları ve sanitizer derlemeleri için
[docs/BUILD.md](https://github.com/saqutlang/saqut/blob/v2/docs/BUILD.md)
dosyasına bakın.

Sırada: [ilk programınız](/tr/hello-world/).
