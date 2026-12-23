---
title: "The saqut Command"
description: "One program, saqut, runs, builds and checks your code."
upcoming: true
---

Every task is a command of the `saqut` program. `run`, `lsp` and `dap` already work today; the other commands arrive with alpha.1.

```sh
saqut run app.sqt
```

## The order

```text
saqut [command] [file] [flags]
```

The command comes first, then the file, and flags always go last.

## Commands

| Command | What it does |
|---|---|
| `saqut run app.sqt` | compiles and runs |
| `saqut build app.sqt -o app.elf` | writes a single executable (ELF) file |
| `saqut check app.sqt` | only shows the errors |
| `saqut bench app.sqt` | benchmarks the program |
| `saqut ir app.sqt` | prints the intermediate representation |
| `saqut exec "3 + 4 * 2"` | evaluates an expression given on the command line |
| `saqut docs` | documentation built into the program |
| `saqut lsp` | language server, used by [editors](/editor-setup/) |
| `saqut dap` | debugger adapter, used by editors |

For `build`, `-o` is required. Without a name no file is produced and you get an error.

## Arguments for your program

Everything before `--` belongs to `saqut`; everything after it belongs to your program:

```sh
saqut run app.sqt --debug -- input.txt --fast
```

Here `--debug` is read by the compiler (it turns on overflow checks). `input.txt` and `--fast` go to the program. Only the first `--` is removed; later ones reach the program unchanged.

The program reads them with `args` from [`sys`](/sys/):

```saqut title="args.sqt"
import { args } from "sys";

int main() {
    for (const a : string in args()) {
        print(a);
    }
    return 0;
}
```
