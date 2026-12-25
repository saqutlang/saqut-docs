#!/usr/bin/env python3
"""Keep the "Reference" section of the module pages in step with std/*.sqt.

Every std module with an export has a page with `## Reference` (`## Başvuru` under tr/). Below it every exported struct,
class, enum, const and function has a `###` heading with its name; a method has the heading
`Type.method` (`####`). Under each heading is one signature block:

    ```saqut signature

This script writes what is inside those blocks, from the source. Everything else is written by
hand and is never touched. The word `signature` on the fence line is not shown by the site nor
by `saqut docs`, and check-examples.py does not compile such a block.

The name is the first word of the heading; `### HttpFetch struct` keeps its address apart from
that of `### httpFetch`.

A parameter, a struct field or an enum value counts as described when its entry has a list item
that starts with its name in bold: `- **port** ...`.

    scripts/reference.py --check [--std DIR]          list the differences, exit 1 if any
    scripts/reference.py --write MODULE [--std DIR]   rewrite the signature blocks of its pages

A function whose `self` type is exported by the same module is a method of that type. Names that
start with `__` are internal and left out, as are private class members.
"""
import argparse
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

# Modules that are documented on a page with another name. All others: the page has their name.
PAGES = {
    "array": "array-members", "string": "string-members", "cli": "cli-module",
    "thread": "thread-module", "memory": "memory-module", "set": "map", "channel": "thread-members",
    "sync": "thread-members", "stdin": "standard-streams", "stdout": "standard-streams",
    "stderr": "standard-streams", "utf8": "encoding", "latin1": "encoding", "dotenv": "config",
    "ini": "config", "toml": "config",
}

# Built-in types whose std class has an internal name: what a program calls them.
SHOWN_AS = {
    "__Channel": "Channel", "__Mutex": "Mutex", "__Atomic_int": "Atomic", "__Atomic_long": "Atomic",
    "__Atomic_uint": "Atomic", "__Atomic_bool": "Atomic", "__Atomic_decimal": "Atomic",
}

# How a program makes a built-in type (the std constructor is not what it writes), with what to describe.
BUILT_IN = {
    "Channel": ("channel<T>(capacity : int)", ["capacity"]),
    "Mutex": ("mutex<T>(value : T)", ["value"]),
    "Atomic": ("atomic<T>(value : T)", ["value"]),
}

# Public in std, but not something a program should write: left out, with the reason.
HIDDEN = {
    "Mutex.lock": "only the `lock` statement calls it",
    "Mutex.get": "only the `lock` statement calls it",
    "Mutex.unlock": "only the `lock` statement calls it",
}

# A program does not call these constructors (another function makes the value), so they are not shown.
NO_CONSTRUCTOR = {"Database", "Rows", "Value", "GzWriter", "GzReader", "Hasher"}

LANGUAGES = (("en", "", "Reference"), ("tr", "tr", "Başvuru"))
WIDTH = 44  # a longer signature does not fit a phone: one parameter per line

TOKEN = re.compile(r"""
      (?P<comment>//[^\n]*|/\*.*?\*/)
    | (?P<string>"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*')
    | (?P<space>\s+)
    | (?P<word>\w+)
    | (?P<punct>.)
""", re.S | re.X)

OPEN = {"(": ")", "[": "]", "{": "}"}


@dataclass
class Token:
    text: str
    space: bool  # white space or a comment stands before it


@dataclass
class Entry:
    name: str
    blocks: list = field(default_factory=list)  # signature texts, one per overload
    names: list = field(default_factory=list)   # parameters, fields, values to describe

    def signature(self):
        return "\n".join(self.blocks)

    def add(self, block, names):
        self.blocks.append(block)
        self.names += [n for n in names if n not in self.names]


def tokens_of(source):
    out, space = [], False
    for match in TOKEN.finditer(source):
        if match.lastgroup in ("comment", "space"):
            space = True
        else:
            out.append(Token(match.group(), space))
            space = False
    return out


def joined(tokens):
    """The source text again, on one line and without comments."""
    out = ""
    for token in tokens:
        if out and token.space and out[-1] not in "([" and token.text not in ")],;":
            out += " "
        out += token.text
    return out


def closing(tokens, at):
    """The index of the bracket that closes the one at `at`."""
    stack = []
    for i in range(at, len(tokens)):
        text = tokens[i].text
        if text in OPEN:
            stack.append(OPEN[text])
        elif stack and text == stack[-1]:
            stack.pop()
            if not stack:
                return i
    raise ValueError("unbalanced brackets near " + joined(tokens[at:at + 8]))


def split_list(tokens):
    """The parts between the commas that are not inside brackets or `<...>`."""
    parts, start, depth = [], 0, 0
    for i, token in enumerate(tokens):
        if token.text in OPEN or token.text == "<":
            depth += 1
        elif token.text in OPEN.values() or (token.text == ">" and tokens[i - 1].text != "="):
            depth -= 1
        elif token.text == "," and depth == 0:
            parts.append(tokens[start:i])
            start = i + 1
    parts.append(tokens[start:])
    return [part for part in parts if part]


def statement_end(tokens, at):
    """The index of the `;` or `{` that ends the header or statement that starts at `at`."""
    i = at
    while i < len(tokens):
        if tokens[i].text == ";" or tokens[i].text == "{":
            return i
        i = closing(tokens, i) + 1 if tokens[i].text in "([" else i + 1
    raise ValueError("no end of declaration near " + joined(tokens[at:at + 8]))


def skip_statement(tokens, at):
    """The index after the field, method or declaration that starts at `at`."""
    i = at
    while i < len(tokens):
        text = tokens[i].text
        if text == ";":
            return i + 1
        if text in OPEN:
            end = closing(tokens, i)
            # a body ends the declaration; the braces of a value are followed by `;`
            if text == "{" and not (end + 1 < len(tokens) and tokens[end + 1].text == ";"):
                return end + 1
            i = end + 1
        else:
            i += 1
    return i


def parameter_list(header):
    """ of the `(` of the parameters, index of its `)`), or None for no function."""
    i = 0
    while i < len(header):
        if header[i].text == "(":
            end = closing(header, i)
            after = header[end + 1].text if end + 1 < len(header) else ""
            if i > 0 and after in ("", ":") and re.fullmatch(r"\w+|>", header[i - 1].text):
                return i, end
            i = end + 1
        else:
            i += 1
    return None


def name_before(header, paren):
    """The function name in front of `(`, skipping `<...>`."""
    i = paren - 1
    if header[i].text == ">":
        depth = 0
        while i >= 0:
            depth += {">": 1, "<": -1}.get(header[i].text, 0)
            i -= 1
            if depth == 0:
                break
    return i


def function_of(header):
    """(name, signature text without `self`, parameter names, type of `self`)."""
    found = parameter_list(header)
    if not found:
        raise ValueError("not a function: " + joined(header))
    paren, end = found
    name = header[name_before(header, paren)].text
    parameters = split_list(header[paren + 1:end])
    owner = None
    if parameters and parameters[0][0].text == "self":
        owner = joined(parameters[0][2:])
        parameters = parameters[1:]
    head = joined(header[:paren])
    return name, wrapped(head, [joined(p) for p in parameters]), [p[0].text for p in parameters], owner


def wrapped(head, parameters):
    line = f"{head}({', '.join(parameters)})"
    if len(line) <= WIDTH or not parameters:
        return line
    indent = head[:len(head) - len(head.lstrip())]
    inner = ",\n".join(f"{indent}    {parameter}" for parameter in parameters)
    return f"{head}(\n{inner}\n{indent})"


def add_entry(entries, name, block, names):
    if name in HIDDEN:
        return
    entries.setdefault(name, Entry(name)).add(block, names)


def read_class(entries, class_name, shown, header, body):
    # One std class per held type stands for `atomic<T>`: the int one is shown, with `T` for `int`.
    if shown == "Atomic":
        if class_name != "__Atomic_int":
            return
        body = [Token("T", t.space) if t.text == "int" else t for t in body]
    header = [Token(shown, t.space) if t.text == class_name else t for t in header]
    fields, constructors, names, methods, i = [], [], [], [], 0
    while i < len(body):
        public, private = False, False
        while body[i].text in ("public", "private", "protected", "virtual", "override", "static"):
            public = public or body[i].text == "public"
            private = private or body[i].text in ("private", "protected")
            i += 1
        if body[i].text == "{":  # `public { ... }` groups are not used by std
            raise ValueError(f"class {class_name}: member groups are not supported")
        if body[i].text == class_name and body[i + 1].text == "(":
            end = closing(body, i + 1)
            if not private and shown not in NO_CONSTRUCTOR:
                parameters = split_list(body[i + 2:end])
                constructors.append(wrapped("    " + shown, [joined(p) for p in parameters]) + ";")
                names += [p[0].text for p in parameters]
            i = skip_statement(body, i)
            continue
        stop = statement_end(body, i)
        member = body[i:stop]
        if public:
            if parameter_list(member):
                methods.append(function_of(member))
            else:
                text = joined(member)
                fields.append(f"    {text};")
                names.append(re.findall(r"\w+", text.split("=")[0])[-1])
        i = skip_statement(body, i)
    lines = fields + constructors
    text = joined(header) + (" {\n" + "\n".join(lines) + "\n}" if lines else " {}")
    if shown in BUILT_IN and class_name.startswith("__"):
        add_entry(entries, shown, *BUILT_IN[shown])
    else:
        add_entry(entries, shown, text, names)
    for name, signature, parameters, _ in methods:
        add_entry(entries, f"{shown}.{name}", signature, parameters)


def read_module(source):
    """The entries of one std file, in the order of the source."""
    tokens = tokens_of(source)
    entries, functions, types, i = {}, [], set(), 0
    while i < len(tokens):
        if tokens[i].text != "export":
            i = skip_statement(tokens, i)
            continue
        i += 1
        kind = tokens[i].text
        if kind in ("struct", "class", "enum"):
            name = tokens[i + 1].text
            brace = i + 2
            while tokens[brace].text != "{":
                brace += 1
            end = closing(tokens, brace)
            body = tokens[brace + 1:end]
            i = end + 1
            shown = SHOWN_AS.get(name, name)
            if shown.startswith("__"):
                continue
            types.add(shown)
            if kind == "class":
                read_class(entries, name, shown, header_of(tokens, brace), body)
            elif kind == "struct":
                header = header_of(tokens, brace)
                fields = []
                start = 0
                for at, token in enumerate(body):
                    if token.text == ";":
                        fields.append(body[start:at])
                        start = at + 1
                lines = "".join(f"    {joined(f)};\n" for f in fields)
                add_entry(entries, name, f"{joined(header)} {{\n{lines}}}", [f[0].text for f in fields])
            else:
                values = [joined(v) for v in split_list(body)]
                lines = ",\n".join("    " + v for v in values)
                add_entry(entries, name, f"enum {name} {{\n{lines}\n}}",
                          [re.match(r"\w+", v).group() for v in values])
        elif kind in ("const", "let"):
            end = i
            while tokens[end].text != ";":
                end = closing(tokens, end) + 1 if tokens[end].text in OPEN else end + 1
            name = tokens[i + 1].text
            if not name.startswith("__"):
                text = joined(tokens[i:end])
                if len(text) > WIDTH:  # the value goes on its own line
                    text = text.replace(" = ", " =\n    ", 1)
                add_entry(entries, name, text, [])
            i = end + 1
        else:
            stop = statement_end(tokens, i)
            function = function_of(tokens[i:stop])
            if not function[0].startswith("__"):
                functions.append(function)
                entries.setdefault(("function", len(functions) - 1), None)  # keeps the place
            i = skip_statement(tokens, i)
    ordered = {}
    for key, entry in entries.items():
        if entry is not None:
            ordered.setdefault(key, entry)
            continue
        name, signature, parameters, owner = functions[key[1]]
        owner_name = re.match(r"\w*", owner).group() if owner else None
        if owner_name in types:
            name = f"{owner_name}.{name}"
        add_entry(ordered, name, signature, parameters)
    return ordered


def header_of(tokens, brace):
    """`struct Name<...>` (and `extends ...`) in front of the `{` at `brace`."""
    at = brace
    while tokens[at].text not in ("struct", "class"):
        at -= 1
    return tokens[at:brace]


# ---- pages

FENCE = re.compile(r"^(`{3,}|~{3,})(.*)$")


@dataclass
class Section:
    name: str
    level: int
    start: int                                  # line of the heading
    end: int = 0
    blocks: list = field(default_factory=list)  # (first line, line after the last) inside fences


def read_page(text, title):
    """The entries of the reference section of a page, or None when it has no such section."""
    lines = text.split("\n")
    sections, inside, found, fence, block = [], False, False, None, None
    for number, line in enumerate(lines):
        stripped = line.strip()
        if fence:
            if stripped.startswith(fence) and set(stripped) == {fence[0]}:
                if block is not None:
                    sections[-1].blocks.append((block, number))
                fence, block = None, None
            continue
        opening = FENCE.match(stripped)
        if opening:
            fence = opening.group(1)
            if inside and sections and "signature" in opening.group(2).split():
                block = number + 1
            continue
        heading = re.match(r"^(#{2,4}) +(.*?)\s*$", line)
        if not heading:
            continue
        level = len(heading.group(1))
        if inside and sections and not sections[-1].end:
            sections[-1].end = number
        if level == 2:
            inside = heading.group(2) == title
            found = found or inside
        elif inside:
            # `### HttpFetch struct`: the first word is the name; more words make the address unique
            sections.append(Section(heading.group(2).split()[0].strip("`"), level, number))
    if sections and not sections[-1].end:
        sections[-1].end = len(lines)
    return sections if found else None


def pages_of(modules):
    pages = {}
    for module in modules:
        pages.setdefault(PAGES.get(module, module), []).append(module)
    return pages


def entries_of(std, modules):
    entries = {}
    for module in modules:
        for name, entry in read_module((std / f"{module}.sqt").read_text(encoding="utf-8")).items():
            target = entries.setdefault(name, Entry(name))
            for block in entry.blocks:
                target.add(block, entry.names)
    return entries


def page_path(docs, folder, slug):
    return docs / folder / f"{slug}.md"


def address_of(heading):
    """The anchor the site gives a heading, before it numbers repeated ones."""
    return re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")


def repeated_addresses(text):
    """Headings of a page that would share an anchor: a link to one would depend on their order."""
    plain = re.sub(r"^(`{3,}|~{3,}).*?^\1[ \t]*$", "", text, flags=re.M | re.S)
    seen, repeated = set(), []
    for heading in re.findall(r"^#{2,6} +(.*?)\s*$", plain, re.M):
        address = address_of(heading)
        if address in seen:
            repeated.append(address)
        seen.add(address)
    return repeated


def check_page(where, text, sections, entries):
    lines = text.split("\n")
    problems, seen, owner = [], set(), None
    for address in repeated_addresses(text):
        problems.append(f"{where}: two headings have the address #{address}")
    for section in sections:
        if section.level == 3:
            owner = section.name
        elif section.level == 4 and section.name.split(".")[0] != owner:
            problems.append(f"{where}: `{section.name}` does not stand under `{section.name.split('.')[0]}`")
        entry = entries.get(section.name)
        if section.name in seen:
            problems.append(f"{where}: `{section.name}` has two entries")
        seen.add(section.name)
        if not entry:
            problems.append(f"{where}: `{section.name}` is not exported (any more)")
            continue
        level = 4 if "." in section.name else 3
        if section.level != level:
            problems.append(f"{where}: `{section.name}` needs a heading of level {level}")
        if len(section.blocks) != 1:
            problems.append(f"{where}: `{section.name}` needs one signature block, has {len(section.blocks)}")
        elif "\n".join(lines[slice(*section.blocks[0])]) != entry.signature():
            problems.append(f"{where}: the signature of `{section.name}` is out of date")
        body = "\n".join(lines[section.start:section.end])
        for name in entry.names:
            if not re.search(rf"^- \*\*`?{re.escape(name)}`?\*\*", body, re.M):
                problems.append(f"{where}: `{section.name}` does not describe `{name}`")
    for name in entries:
        if name not in seen:
            problems.append(f"{where}: exported `{name}` has no entry")
    return problems


def check(std, root):
    docs = root / "src" / "content" / "docs"
    llms = root / "public" / "llms.txt"
    index = llms.read_text(encoding="utf-8") if llms.exists() else ""
    problems, converted = [], []
    modules = sorted(path.stem for path in std.glob("*.sqt"))
    for slug, names in sorted(pages_of(modules).items()):
        entries = entries_of(std, names)
        texts, found = {}, {}
        for language, folder, title in LANGUAGES:
            path = page_path(docs, folder, slug)
            if path.exists():
                texts[language] = path.read_text(encoding="utf-8")
                found[language] = read_page(texts[language], title)
        if all(sections is None for sections in found.values()):
            problems += [f"{slug}.md: `{module}` has no reference section" for module in names
                         if entries_of(std, [module])]
            continue
        converted.append(slug)
        for language, folder, title in LANGUAGES:
            where = str(Path(folder, f"{slug}.md"))
            if found.get(language) is None:
                problems.append(f"{where}: no `## {title}` section")
                continue
            problems += check_page(where, texts[language], found[language], entries)
            address = f"/{folder}/{slug}/" if folder else f"/{slug}/"
            if f"https://saqut.com{address})" not in index:
                problems.append(f"public/llms.txt: {address} is missing")
        if found.get("en") is not None and found.get("tr") is not None:
            english = [s.name for s in found["en"]]
            turkish = [s.name for s in found["tr"]]
            if english != turkish:
                only = sorted(set(english) ^ set(turkish))
                problems.append(f"{slug}: the two languages list different entries "
                                + (f"({', '.join(only)})" if only else "(other order)"))
    return problems, converted


def write(std, root, module):
    docs = root / "src" / "content" / "docs"
    slug = PAGES.get(module, module)
    modules = sorted(m for m in (p.stem for p in std.glob("*.sqt")) if PAGES.get(m, m) == slug)
    if module not in modules:
        sys.exit(f"no such module: {std / (module + '.sqt')}")
    entries = entries_of(std, modules)
    for _, folder, title in LANGUAGES:
        path = page_path(docs, folder, slug)
        text = path.read_text(encoding="utf-8") if path.exists() else ""
        sections = read_page(text, title)
        where = str(Path(folder, f"{slug}.md"))
        if sections is None:
            print(f"{where}: no `## {title}` section, nothing written")
            continue
        lines, changed = text.split("\n"), 0
        for section in reversed(sections):  # from the end, so that line numbers stay true
            entry = entries.get(section.name)
            if not entry:
                continue
            new = entry.signature().split("\n")
            if section.blocks:
                first, last = section.blocks[0]
                if lines[first:last] != new:
                    lines[first:last] = new
                    changed += 1
            else:
                at = section.start + 1
                lines[at:at] = ["", "```saqut signature", *new, "```"]
                changed += 1
        if changed:
            path.write_text("\n".join(lines), encoding="utf-8")
        missing = [name for name in entries if name not in {s.name for s in sections}]
        print(f"{where}: {changed} signature blocks written"
              + (f"; no heading yet for: {', '.join(missing)}" if missing else ""))


def main():
    root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description="Keep the reference sections in step with std/.")
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--check", action="store_true")
    action.add_argument("--write", metavar="MODULE")
    parser.add_argument("--std", type=Path, default=root.parent.parent / "saqutcompiler-v2" / "std")
    parser.add_argument("--root", type=Path, default=root, help="the site directory")
    args = parser.parse_args()
    if not list(args.std.glob("*.sqt")):
        sys.exit(f"no std sources in {args.std} (use --std)")
    if args.write:
        write(args.std, args.root, args.write)
        return
    problems, converted = check(args.std, args.root)
    for problem in problems:
        print(problem)
    print(f"{len(converted)} converted pages ({', '.join(converted) or '-'}), {len(problems)} problems")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
