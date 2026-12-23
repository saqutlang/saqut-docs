---
title: "stdin, stdout and stderr"
description: "Read the program's input and write to its output and error streams."
upcoming: true
---

A program receives text on its **standard input** and writes to **standard output**. Error messages go to **standard error**, so they can be separated from the results.

## stdin

- `Result<opt<string>> readLine()`<br />the next line, without the line break; null when the input has ended
- `Result<string> readAll()`<br />all of the input as text
- `Result<byte[]> readBytes()`<br />input as bytes

```saqut title="lines.sqt"
import { readLine } from "stdin";

Result<int> count() {
    let total : int = 0;
    while (true) {
        let line : opt<string> = readLine()?;
        if (line == null) {
            break;
        }
        total += 1;
    }
    return total;
}

int main() {
    print(count() ?? -1);
    return 0;
}
```

## stdout and stderr

Both modules have the same two functions:

- `Result<void> write(text : string)`
- `Result<void> writeBytes(data : byte[])`

Unlike `print`, `write` is called with exactly the text you give; put `\n` yourself where a line has to end.

```saqut title="write.sqt"
import { write } from "stdout";
import { write as writeError } from "stderr";

Result<int> report() {
    write("result: ")?;
    write("42\n")?;
    writeError("warning: example\n")?;
    return 0;
}

int main() {
    return report() ?? 1;
}
```

All of these fail when the stream cannot be read or written.
