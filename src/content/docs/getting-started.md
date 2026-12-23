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

./build.sh
```

`scripts/ci/build-llvm.sh` is needed once. It downloads and compiles LLVM into `llvm-install-shared/` inside the repository; this takes a long time and a lot of disk space. `./build.sh` builds saQut itself as `build/saqut`. Run it again after every update; only what changed is compiled.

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

## VS Code

Install the extension once (this step needs `npm` and a network connection):

```sh
editors/vscode/build.sh --install
```

Then open the repository folder in VS Code, trust it, and open any `.sqt` file. The ▷ button at the top right runs the file. **F5** debugs it: click left of a line number to set a breakpoint, then step with F10 and F11. [Editor setup](/editor-setup/) lists the rest.

For the LLVM settings and for sanitizer builds, see
[docs/BUILD.md](https://github.com/saqutlang/saqut/blob/v2/docs/BUILD.md)
(in Turkish).

Next: [your first program](/hello-world/).
