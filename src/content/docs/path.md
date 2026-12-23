---
title: "path"
description: "Work with file path texts."
upcoming: true
---

The `path` module works on the **text** of paths. It does not look at the disk.

```text
string join(parts : string[])        // joins parts into one path
string normalize(path : string)      // tidies a path
string dirname(path : string)        // the directory part
string basename(path : string)       // the last part
string extension(path : string)      // the file extension
bool   isAbsolute(path : string)     // does it start at the root
string separator()                   // the character between parts
```

None of them returns a `Result`.

```c title="use.sqt"
import { join, dirname, basename, extension, isAbsolute, separator, normalize } from "path";

int main() {
    let file : string = join(["photos", "2026", "cat.png"]);
    print(file);
    print(dirname(file));
    print(basename(file));
    print(extension(file));
    print(isAbsolute(file).toString());
    print(normalize("photos/../photos/cat.png"));
    print(separator());
    return 0;
}
```
