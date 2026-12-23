---
title: "fs"
description: "Read, write and manage files and directories."
upcoming: true
---

The `fs` module works with files and directories. What can fail returns a [`Result`](/errors/).

## Reading

- `Result<byte[]> readFile(path : string)`
- `Result<byte[]> readFile(path : string, offset : long, size : int)`

The first reads a whole file, the second `size` bytes from position `offset`; use it to read a very large file piece by piece. There are no open file handles. Both give bytes; [`utf8` or `latin1`](/encoding/) turn them into text. They fail when the file cannot be read.

```saqut title="read.sqt"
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

- `Result<void> writeFile(path : string, data : byte[])`<br />writes the file: creates it if missing, replaces the content if it exists
- `Result<void> appendFile(path : string, data : byte[])`<br />adds data at the end; creates the file if missing
- `Result<void> createFile(path : string)`<br />creates a file; an error if it already exists
- `Result<void> copyFile(from_ : string, to : string)`<br />copies a file, overwriting the target
- `Result<void> renameFile(from_ : string, to : string)`<br />renames a file, overwriting the target
- `Result<void> removeFile(path : string)`<br />deletes a file

Each fails when the operation cannot be done. `Result<void>` is a result that carries no value, only success or the error.

```saqut title="write.sqt"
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

- `bool existsFile(path : string)`<br />is there a file
- `bool isFile(path : string)`<br />is it a file
- `bool isDirectory(path : string)`<br />is it a directory
- `Result<bool> isEmpty(path : string)`<br />is the file or directory empty
- `Result<long> fileSize(path : string)`<br />size in bytes
- `Result<long> modifiedTime(path : string)`<br />time of the last change, in Unix milliseconds

The `bool` functions do not fail; the others fail when the path cannot be examined.

```saqut title="info.sqt"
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

- `Result<string[]> list(path : string)`<br />the names (not paths) in a directory, sorted
- `Result<string[]> walk(path : string)`<br />the full paths of everything below, at any depth; it does not follow symbolic links
- `Result<void> mkdir(path : string)`<br />creates one directory; an error if the parent is missing or the name exists
- `Result<void> rmdir(path : string)`<br />removes an empty directory
- `Result<void> removeAll(path : string)`<br />removes a directory with its contents

`rmdir` fails on a directory that is not empty.

```saqut title="dirs.sqt"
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
