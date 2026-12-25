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
| Automatic import | choosing a name from another module adds the `import` line |
| Parameter help | shows the parameters while you write a call |
| Quick fix | writes a missing `import` |
| Run File | the ▷ button saves the file and runs it in a terminal |
| Debugging | press F5: breakpoints, stepping, variables |

### Automatic import

Type `readF` inside a function. The list offers `readFile`; press Enter. The name is completed and this line is added at the top of the file:

```saqut fragment
import { readFile } from "fs";
```

It works for standard modules and for the exported names of your own files.

If you have already written a name without importing it, the error says `import it: import { ... } from "...";`. Put the cursor on it and press Ctrl+. to choose the quick fix.

### Parameter help

Type `readFile(` and a small box shows the parameters and the result type. As you type commas, it marks the parameter you are on.

### Your notes in the editor

Write a comment right above a function to say what it does. The editor shows that text when you hover over the name, in the completion list and in parameter help. `//` lines, `/* ... */` and `/** ... */` all work.

```saqut title="doc.sqt"
/** Adds the tax to a price. */
int withTax(price : int) {
    return price + price / 10;
}

int main() {
    print(withTax(200));
    return 0;
}
```

```text output
220
```

Tags such as `@param` are shown as you wrote them.

### Find all references

Put the cursor on a name, such as a function called `area`, and press Shift+F12. The list shows where the name is used, also in other files of the folder you opened, even files that are not open in the editor.

### Errors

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
