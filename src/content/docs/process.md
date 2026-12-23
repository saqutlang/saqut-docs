---
title: "process"
description: "The running program itself, other programs and signals."
upcoming: true
---

`exit` from this module already works today; the rest of the page does not yet.

A **process** is a running program. The `process` module works with your own and starts others.

## Your own program

- `void exit(code : int)`<br />ends the program now with this code
- `int pid()`<br />process number
- `Result<string> cwd()`<br />current directory
- `Result<void> chdir(path : string)`<br />changes it

`exit` flushes the output and ends at once; it does not wait for threads. `cwd` and `chdir` fail when the directory cannot be read or entered.

```saqut title="basic.sqt"
import { exit, pid, cwd, chdir } from "process";

Result<int> work() {
    print(pid());
    print(cwd()?);
    chdir("/tmp")?;
    print(cwd()?);
    return 0;
}

int main() {
    if ((work() ?? 1) != 0) {
        exit(1);
    }
    return 0;
}
```

## Running another program

- `Result<ExecResult> exec(program : string, args : string[])`
- `Result<ExecResult> exec(program : string, args : string[], input : byte[])`
- `struct ExecResult { code : int; output : byte[]; errorOutput : byte[]; }`

`exec` looks the program up in `PATH` and waits until it ends. It does **not** start a shell: each argument arrives exactly as written, so a space or `;` in a file name cannot turn into a command. The result is an error only when the program cannot be started. A non-zero `code` is not an error. For large input use the form with `input`; it writes and reads at the same time.

```saqut title="exec.sqt"
import { exec, ExecResult } from "process";

Result<int> status() {
    let r : ExecResult = exec("git", ["status"])?;
    print(r.output as string);
    print(r.code);
    return r.code;
}

int main() {
    return status() ?? 1;
}
```

## Reading output while it runs

- `Result<Process> startProcess(program : string, args : string[])`

A `Process` has:

| Member | What it is |
|---|---|
| `output`, `errorOutput` | `channel<byte[]>`: what the program writes |
| `input.write(data)`, `input.close()` | send to the program's input |
| `wait()` | the exit code; 128 plus the signal number if a signal ended it |
| `kill()` | ends it for certain (`SIGKILL`) |

If you do not read the output, the other program waits; memory does not grow. A started program keeps running after yours ends, so call `kill` if you want it stopped. Nothing is closed automatically.

```saqut title="stream.sqt"
import { startProcess, Process } from "process";

Result<int> ping() {
    let p : Process = startProcess("ping", ["-c", "3", "localhost"])?;
    for (const part : byte[] in p.output) {
        print(part as string);
    }
    let code : int = p.wait()?;
    return code;
}

int main() {
    return ping() ?? 1;
}
```

## Signals

- `Result<channel<int>> signals(numbers : int[])`

A **signal** is a message from the operating system, such as the one sent by `Ctrl+C` (number 2). `signals` gives them to you on a channel.

```saqut title="signal.sqt"
import { signals } from "process";

Result<int> waitForCtrlC() {
    let interrupts : channel<int> = signals([2])?;
    print("press Ctrl+C");
    let number : int = interrupts.receive() ?? 0;
    print(number);
    return 0;
}

int main() {
    return waitForCtrlC() ?? 1;
}
```
