---
title: "terminal"
description: "Ask whether the program runs in a terminal."
upcoming: true
---

The `terminal` module has one function.

```text
bool isTTY()    // true when attached to a terminal
```

It helps a program decide whether to print decorations that make no sense in a file.

```c title="use.sqt"
import { isTTY } from "terminal";

int main() {
    if (isTTY()) {
        print("running in a terminal");
    } else {
        print("output is redirected");
    }
    return 0;
}
```
