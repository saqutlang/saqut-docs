---
title: "Editor Setup"
description: "The VS Code extension for saQut: highlighting, errors as you type, completion and debugging."
---

There is a VS Code extension in the compiler repository, in `editors/vscode/`. It is in beta.

## Install

1. [Build saQut](/getting-started/) with `./build.sh`.
2. From the repository directory, build and install the extension. This step needs `npm` and a network connection:

```sh
editors/vscode/build.sh --install
```

3. Open the repository folder in VS Code, trust it, and open a `.sqt` file. The extension uses `build/saqut` of the opened folder. To write saQut in another folder, set `saqut.path` to the full path of `build/saqut`.

## What it does

| Feature | Notes |
|---|---|
| Syntax highlighting | |
| Errors as you type | the same messages the compiler prints, such as the one below |
| Go to definition, hover information, references, outline | |
| Completion | also inside the path of an `import` |
| Run File | the ▷ button saves the file and runs it in a terminal |
| Debugging | press F5: breakpoints, stepping, variables |

```saqut title="bug.sqt"
int main() {
    let total : int = "ten";
    return 0;
}
```

```text error
bug.sqt:2:23: error: cannot initialize int variable `total` with string [TypeMismatch]
hint: convert explicitly with `as`
```

The commands `saQut: Run File` and `saQut: Restart Language Server` are in the command palette. Restart the server after you rebuild `saqut`.

The extension talks to `saqut lsp` (language server) and `saqut dap` (debugger). Rename and semantic coloring are not available.
