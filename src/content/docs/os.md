---
title: "os"
description: "Information about the computer and its memory."
upcoming: true
---

The `os` module tells you about the machine the program runs on.

```text
string      osName()            // name of the operating system
string      osArch()            // processor architecture
string      osHostname()        // name of the computer
opt<string> osUser()            // user name, or null
long        memoryTotal()       // memory of the machine, in bytes
long        memoryAvailable()   // memory available, in bytes
long        processMemory()     // memory used by this program, in bytes
```

None of them returns a `Result`; `osUser` is `null` when there is no name.

```c title="use.sqt"
import { osName, osArch, osHostname, osUser, memoryTotal, memoryAvailable, processMemory } from "os";

int main() {
    print(osName());
    print(osArch());
    print(osHostname());
    print(osUser() ?? "unknown");
    print(memoryTotal().toString());
    print(memoryAvailable().toString());
    print(processMemory().toString());
    return 0;
}
```
