---
title: "sys"
description: "Environment variables and program arguments."
upcoming: true
---

The `sys` module gives a program what it was started with.

- `opt<string> env(name : string)`<br />an environment variable, or null if it is not set
- `string[] args()`<br />the arguments of the program; the program name is not among them

An **environment variable** is a named text the operating system passes to programs. [The command page](/cli/) shows how arguments are written after `--`.

```saqut title="use.sqt"
import { env, args } from "sys";

int main() {
    print(env("HOME") ?? "not set");
    print(args().length);
    return 0;
}
```
