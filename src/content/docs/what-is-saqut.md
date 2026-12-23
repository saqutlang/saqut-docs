---
title: What is saQut
description: What saQut 2 is, what it gives you, and which parts work today.
---

saQut is a statically typed, compiled language for **Linux x86-64**. Source files
end in `.sqt`. The compiler turns them into machine code through LLVM.

```c title="hello.sqt"
int main() {
    print("Hello, saQut");
    return 0;
}
```

```text output
Hello, saQut
```

## What the language has

- **Types:** structs, classes with single inheritance, interfaces, enums and generics.
- **Explicit conversions:** a value does not change its numeric type on its own; you write `as`.
- **Empty values:** only `opt<T>` can be empty.
- **Errors:** expected failures are `Result<T>` values. A mistake such as an index out of range stops the program with a panic, which cannot be caught.
- **Memory:** reference counting frees objects, and a cycle collector frees objects that only reference each other. You do not write `free`.
- **Concurrency:** green threads started with `spawn`, channels, `mutex` and `atomic`. There is no `async` or `await`.

## Status

saQut 2 is in beta. "Stable" means implemented and covered by tests, not that the
syntax is frozen.

| Feature | Status |
|---|---|
| Structs, classes, interfaces, enums, generics, lambdas, modules | Stable |
| `opt<T>`, `Result<T>`, bounds and arithmetic checks | Stable |
| Reference counting with cycle collection, `weak<T>` | Stable |
| Standard library: strings, arrays, math | Stable |
| Green threads, channels, `mutex`, `atomic` | Beta |
| VS Code extension (syntax highlighting) | Beta |
| Standalone executables | Experimental |
| Debug information for gdb and lldb | Experimental |
| Calling C code, files and networking | Planned |
| Language server and debugger integration | Planned |
| Single-file installation | Planned |

Modules and types planned for the next release are listed in [Coming in alpha.1](/coming-in-alpha-1/).

## saQut 1

Version 1 is a different, simpler language: code written for it does not compile
with saQut 2. It stays on the
[`1.0.1` branch](https://github.com/saqutlang/saqut/tree/1.0.1), with builds under
[Releases](https://github.com/saqutlang/saqut/releases).

## License

saQut 2 is released under the
[MIT license](https://github.com/saqutlang/saqut/blob/v2/LICENSE).
