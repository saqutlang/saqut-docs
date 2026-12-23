---
title: Installation
description: Build saQut 2 from source on Linux x86-64 and run an example.
---

There are no prebuilt saQut 2 packages yet, so you build it from source.

## Requirements

- Linux x86-64
- Git
- CMake 3.16 or newer
- Ninja
- Python 3
- A C++20 compiler
- The development files of zlib, zstd and libxml2

On Ubuntu:

```sh
sudo apt-get install ninja-build zlib1g-dev libzstd-dev libxml2-dev
```

## Build

```sh
git clone -b v2 https://github.com/saqutlang/saqut.git
cd saqut

scripts/ci/build-llvm.sh

cmake -S . -B build -G Ninja -DCMAKE_BUILD_TYPE=Release
cmake --build build
```

`scripts/ci/build-llvm.sh` is needed once. It downloads and compiles LLVM into
`llvm-install-shared/` inside the repository. This takes a long time and a lot of
disk space. The last two commands build saQut itself.

## Check the result

From the repository directory, run one of the examples:

```sh
./build/saqut run examples/threads.sqt
```

It prints:

```text
204
```

The other pages write `saqut` for this `build/saqut` program. To type it the same
way, define an alias in the repository directory:

```sh
alias saqut="$PWD/build/saqut"
```

For the LLVM settings and for sanitizer builds, see
[docs/BUILD.md](https://github.com/saqutlang/saqut/blob/v2/docs/BUILD.md)
(in Turkish).

Next: [your first program](/hello-world/).
