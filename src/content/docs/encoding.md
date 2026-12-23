---
title: "utf8 and latin1"
description: "Turn text into bytes and bytes into text."
upcoming: true
---

Files and streams carry bytes. An **encoding** says which bytes stand for which letters. Both modules have the same two functions:

```text
byte[]         encode(text : string)    // text to bytes
Result<string> decode(data : byte[])    // bytes to text; an error if the bytes are not valid
```

Nothing is converted behind your back: you choose the encoding and call it.

```c title="use.sqt"
import { encode, decode } from "utf8";
import { encode as toLatin1, decode as fromLatin1 } from "latin1";

int main() {
    let bytes : byte[] = encode("kuş");
    print(bytes.length);
    print(decode(bytes) ?? "invalid");

    let other : byte[] = toLatin1("abc");
    print(fromLatin1(other) ?? "invalid");
    return 0;
}
```

The conversions `text as byte[]` and `bytes as string` exist today. `bytes as string` checks nothing; `utf8` `decode` reports invalid input.
