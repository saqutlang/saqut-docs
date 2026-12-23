---
title: "Editor Setup"
description: "The VS Code extension for saQut: highlighting, errors as you type, completion and debugging."
---

saQut comes with a VS Code extension. It is in beta.

## Install

1. [Install saQut](/getting-started/).
2. Install the extension from the unpacked archive (or from the `.vsix` file on the [releases page](https://github.com/saqutlang/saqut/releases)):

```sh
code --install-extension saqut-lang-*.vsix
```

3. Open a folder in VS Code, trust it, and open a `.sqt` file. The extension looks for `saqut` in your `PATH`. If it is somewhere else, set `saqut.path` to its full path.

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

The commands `saQut: Run File` and `saQut: Restart Language Server` are in the command palette. Restart the server after you update `saqut`.

The extension talks to `saqut lsp` (language server) and `saqut dap` (debugger). Rename and semantic coloring are not available.
