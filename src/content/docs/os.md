---
title: "os"
description: "Information about the computer and its memory."
upcoming: true
---

The `os` module tells you about the machine the program runs on.

- `string osName()`<br />name of the operating system
- `string osArch()`<br />processor architecture
- `string osHostname()`<br />name of the computer
- `opt<string> osUser()`<br />user name, or null
- `long memoryTotal()`<br />memory of the machine, in bytes
- `long memoryAvailable()`<br />memory available, in bytes
- `long processMemory()`<br />memory used by this program, in bytes

None of them returns a `Result`; `osUser` is `null` when there is no name.

```saqut title="use.sqt"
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
