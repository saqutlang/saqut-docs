---
title: "time"
description: "The clock time and measuring durations."
upcoming: true
---

The `time` module has two clocks.

```text
long nowMillis()         // wall clock time in milliseconds
long monotonicNanos()    // a clock for measuring durations, in nanoseconds
```

The **wall clock** tells what time it is and can be changed, for example when the computer's clock is corrected. The **monotonic** clock never goes back, so use it to measure how long something takes: read it twice and subtract. There is no date type yet.

```c title="use.sqt"
import { nowMillis, monotonicNanos } from "time";

int main() {
    let start : long = monotonicNanos();
    let total : long = 0;
    for (let i : int = 0; i < 1000; i += 1) {
        total += i as long;
    }
    let elapsed : long = monotonicNanos() - start;
    print(elapsed.toString());
    print(nowMillis().toString());
    return 0;
}
```
