#!/usr/bin/env python3
"""Tests of reference.py: python3 scripts/test_reference.py"""
import contextlib
import io
import tempfile
import unittest
from pathlib import Path

import reference

STD = '''// export void commented(x : int);
/* export void blockCommented(x : int); */
import { a } from "b";

int hidden(x : int) : rt_hidden from "runtime";
string text = "export void inString() {";

export struct Box {
    size : int; // a ) comment
    label : opt<string>;
}

export enum Color {
    Red,
    Green
}

export const LIMIT : int = 10;

export class Bag<K : Hashable> {
    private items : K[];
    public int size;

    Bag() {
        this.items = [];
    }

    public void add(item : K) {
        print("}");
    }

    private void secret() {
    }
}

export class __Internal {
    public void no() {
    }
}

export void __internal() {
}

export Result<Box> open(path : string,  // ( comment
                        flags : int) {
    return Error("export void no()");
}

export Result<Box> open(path : string) {
    return open(path, 0);
}

export Result<void> close(self : Box) {
    return;
}

export T[] pick<T>(from_ : T[], act : void(T, int)) {
    return from_;
}
'''

PAGE = '''---
title: "m"
---

Intro.

## {title}

### Box

```saqut signature
```

- **size** how big
- **label** the name

#### Box.close

```saqut signature
```

### Color

```saqut signature
```

- **Red** red
- **Green** green

### LIMIT

```saqut signature
```

### Bag

```saqut signature
```

- **size** count

#### Bag.add

```saqut signature
```

- **item** what to add

### open

```saqut signature
```

- **path** where
- **flags** how

### pick

```saqut signature
```

- **from_** the list
- **act** called for each

## Scenarios

```saqut
int main() {{ return 0; }}
```
'''


class ReferenceTest(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        self.std = self.root / "std"
        self.std.mkdir()
        (self.std / "m.sqt").write_text(STD, encoding="utf-8")
        for folder, title in (("", "Reference"), ("tr", "Başvuru")):
            page = self.root / "src" / "content" / "docs" / folder / "m.md"
            page.parent.mkdir(parents=True, exist_ok=True)
            page.write_text(PAGE.format(title=title), encoding="utf-8")
        (self.root / "public").mkdir()
        (self.root / "public" / "llms.txt").write_text(
            "(https://saqut.com/m/)\n(https://saqut.com/tr/m/)\n", encoding="utf-8")
        self.write()

    def write(self):
        with contextlib.redirect_stdout(io.StringIO()):
            reference.write(self.std, self.root, "m")

    def problems(self):
        return reference.check(self.std, self.root)[0]

    def change(self, name, old, new):
        path = self.root / name
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1), encoding="utf-8")

    def assert_found(self, *words):
        found = self.problems()
        for word in words:
            self.assertTrue(any(word in problem for problem in found), f"{word!r} not in {found}")

    def test_source_reading(self):
        entries = reference.read_module(STD)
        self.assertEqual(list(entries), ["Box", "Color", "LIMIT", "Bag", "Bag.add", "open",
                                         "Box.close", "pick"])
        self.assertEqual(entries["open"].signature(),
                         "Result<Box> open(path : string, flags : int)\nResult<Box> open(path : string)")
        self.assertEqual(entries["Box.close"].signature(), "Result<void> close()")
        self.assertEqual(entries["pick"].signature(), "T[] pick<T>(from_ : T[], act : void(T, int))")
        self.assertEqual(entries["Bag"].signature(),
                         "class Bag<K : Hashable> {\n    int size;\n    Bag();\n}")

    def test_built_in_types(self):
        source = "".join(
            f"export class __Atomic_{t} {{ __Atomic_{t}({t} v) {{}} public {t} get() {{ return 0; }} }}\n"
            for t in ("int", "long"))
        source = source.replace("(int v)", "(v : int)").replace("(long v)", "(v : long)")
        entries = reference.read_module(source)
        self.assertEqual(entries["Atomic"].signature(), "atomic<T>(value : T)")
        self.assertEqual(entries["Atomic.get"].signature(), "T get()")

    def test_long_constant_breaks_before_its_value(self):
        source = "export const DOUBLE_EPSILON : double = 2.220446049250313e-16;"
        self.assertEqual(reference.read_module(source)["DOUBLE_EPSILON"].signature(),
                         "const DOUBLE_EPSILON : double =\n    2.220446049250313e-16")

    def test_hidden_method(self):
        entries = reference.read_module(
            "export class __Mutex<T> { __Mutex() {} public bool lock() { return true; } }")
        self.assertEqual(list(entries), ["Mutex"])

    def test_constructor_that_programs_do_not_call(self):
        entries = reference.read_module("export class Rows { Rows(db : Db) {} }")
        self.assertEqual(entries["Rows"].signature(), "class Rows {}")

    def test_long_signature_has_one_parameter_per_line(self):
        entries = reference.read_module(
            "export void combine(first : string, second : string) {\n}\n")
        self.assertEqual(entries["combine"].signature(),
                         "void combine(\n    first : string,\n    second : string\n)")

    def test_written_pages_are_clean_and_stable(self):
        self.assertEqual(self.problems(), [])
        page = self.root / "src" / "content" / "docs" / "m.md"
        before = page.read_text(encoding="utf-8")
        self.write()
        self.assertEqual(page.read_text(encoding="utf-8"), before)
        self.assertIn("int main() { return 0; }", before)
        self.assertIn("- **size** how big", before)

    def test_deleted_signature_block(self):
        self.change("src/content/docs/m.md", "```saqut signature\nconst LIMIT : int = 10\n```\n", "")
        self.assert_found("`LIMIT` needs one signature block")

    def test_changed_parameter_in_source(self):
        self.change("std/m.sqt", "flags : int)", "mode : long)")
        self.assert_found("signature of `open` is out of date", "does not describe `mode`")

    def test_new_and_removed_export(self):
        self.change("std/m.sqt", "export const LIMIT", "export const MOST")
        self.assert_found("`LIMIT` is not exported", "exported `MOST` has no entry")

    def test_extra_name_on_the_page(self):
        self.change("src/content/docs/m.md", "## Scenarios", "### ghost\n\n## Scenarios")
        self.assert_found("`ghost` is not exported")

    def test_entry_missing_in_one_language(self):
        path = self.root / "src" / "content" / "docs" / "tr" / "m.md"
        text = path.read_text(encoding="utf-8")
        start, end = text.index("### LIMIT"), text.index("### Bag")
        path.write_text(text[:start] + text[end:], encoding="utf-8")
        self.assert_found("tr/m.md: exported `LIMIT`", "the two languages list different entries (LIMIT)")

    def test_section_missing_in_one_language(self):
        self.change("src/content/docs/tr/m.md", "## Başvuru", "## Other")
        self.assert_found("tr/m.md: no `## Başvuru` section")

    def test_undescribed_parameter(self):
        self.change("src/content/docs/m.md", "- **flags** how\n", "")
        self.assert_found("`open` does not describe `flags`")

    def test_two_headings_with_one_address(self):
        self.change("src/content/docs/m.md", "## Scenarios", "## Open")
        self.assert_found("two headings have the address #open")

    def test_a_second_word_keeps_the_name(self):
        self.change("src/content/docs/m.md", "### Box\n", "### Box struct\n")
        self.change("src/content/docs/tr/m.md", "### Box\n", "### Box struct\n")
        self.assertEqual(self.problems(), [])

    def test_method_under_another_entry(self):
        for path in ("src/content/docs/m.md", "src/content/docs/tr/m.md"):
            page = self.root / path
            text = page.read_text(encoding="utf-8")
            start, end = text.index("#### Box.close"), text.index("### Color")
            method = text[start:end]
            text = text[:start] + text[end:]
            at = text.index("### LIMIT")
            page.write_text(text[:at] + method + text[at:], encoding="utf-8")
        self.assert_found("`Box.close` does not stand under `Box`")

    def test_page_not_in_llms(self):
        self.change("public/llms.txt", "(https://saqut.com/tr/m/)", "")
        self.assert_found("llms.txt: /tr/m/ is missing")

    def test_module_without_section_is_an_error(self):
        (self.std / "other.sqt").write_text("export void f() {\n}\n", encoding="utf-8")
        self.assert_found("`other` has no reference section")


if __name__ == "__main__":
    unittest.main()
