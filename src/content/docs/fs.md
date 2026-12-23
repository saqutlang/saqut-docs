---
title: "fs"
description: "Read, write and manage files and directories."
upcoming: true
---

The `fs` module works with files and directories. What can fail returns a [`Result`](/errors/).

## Reading

```text
Result<byte[]> readFile(path : string)
Result<byte[]> readFile(path : string, offset : long, size : int)
```

The first reads a whole file, the second `size` bytes from position `offset`; use it to read a very large file piece by piece. There are no open file handles. Both give bytes; [`utf8` or `latin1`](/encoding/) turn them into text. They fail when the file cannot be read.

```c title="read.sqt"
import { readFile } from "fs";
import { decode } from "utf8";

int main() {
    let data : byte[] = readFile("notes.txt") catch e {
        print(e.message);
        yield [];
    };
    print(decode(data) ?? "not valid UTF-8");
    return 0;
}
```

## Writing

```text
Result<void> writeFile(path : string, data : byte[])     // writes data to a file
Result<void> appendFile(path : string, data : byte[])    // adds data at the end of a file
Result<void> createFile(path : string)                   // creates a file
Result<void> copyFile(from_ : string, to : string)       // copies a file
Result<void> renameFile(from_ : string, to : string)     // renames a file
Result<void> removeFile(path : string)                   // deletes a file
```

Each fails when the operation cannot be done. `Result<void>` is a result that carries no value, only success or the error.

```c title="write.sqt"
import { writeFile, appendFile } from "fs";
import { encode } from "utf8";

Result<int> save() {
    writeFile("log.txt", encode("first\n"))?;
    appendFile("log.txt", encode("second\n"))?;
    return 0;
}

int main() {
    let done : int = save() catch e {
        print(e.message);
        yield 1;
    };
    return done;
}
```

## Asking about a path

```text
bool         existsFile(path : string)      // is there a file
bool         isFile(path : string)          // is it a file
bool         isDirectory(path : string)     // is it a directory
Result<bool> isEmpty(path : string)         // is it empty
Result<long> fileSize(path : string)        // size in bytes
Result<long> modifiedTime(path : string)    // time of the last change
```

The `bool` functions do not fail; the others fail when the path cannot be examined.

```c title="info.sqt"
import { existsFile, isDirectory, fileSize } from "fs";

int main() {
    if (existsFile("notes.txt")) {
        let size : long = fileSize("notes.txt") ?? 0;
        print(size.toString());
    }
    print(isDirectory("docs").toString());
    return 0;
}
```

## Directories

```text
Result<string[]> list(path : string)        // the entries of a directory
Result<string[]> walk(path : string)        // goes through a directory tree
Result<void>     mkdir(path : string)       // creates a directory
Result<void>     rmdir(path : string)       // removes an empty directory
Result<void>     removeAll(path : string)   // removes a directory with its contents
```

`rmdir` fails on a directory that is not empty.

```c title="dirs.sqt"
import { mkdir, list, removeAll } from "fs";

Result<int> work() {
    mkdir("out")?;
    let names : string[] = list(".")?;
    print(names.length);
    removeAll("out")?;
    return 0;
}

int main() {
    return work() ?? 1;
}
```

## Limits on paths

Linux allows 255 bytes for one name and 4096 for a whole path. A longer path makes `existsFile` give `false` and the others return an error. A path containing a zero byte is refused with an error.
