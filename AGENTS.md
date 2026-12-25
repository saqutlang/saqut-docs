## Writing style (MANDATORY for all docs content)

This is public, Google-indexed content. Write so it does not read as machine-generated.

- **Never use the em dash (`—`, U+2014).** Not in prose, headings, code comments,
  frontmatter, tables, or anywhere else. Use a comma, colon, semicolon,
  parentheses, or split into two sentences instead. Pick whatever is
  grammatically correct in context; do not create comma splices.
  - Also avoid the en dash (`–`, U+2013) in prose; a plain hyphen or "to" (for
    ranges) is fine.
- **Avoid AI-tell filler phrases.** Do not write: "That's the whole idea",
  "That's it", "delve", "dive deep", "it's worth noting", "in a nutshell",
  "the important half", "rest assured", "goes to die", "burning into memory",
  "sails through", "under the hood" as filler, or similar clichés. State the
  fact plainly.
- **Internal links must be absolute**, e.g. `[structs](/structs/)`, never
  relative like `[structs](structs/)` (a relative link 404s from a nested URL).
- Keep prose direct and concrete; prefer short sentences over dashes-as-connectors.

When adding or editing any Markdown/MDX under `src/content/docs/`, apply the
above and grep the file for `—` before finishing (there must be zero matches).

## Development

When starting the dev server, use background mode:

```
astro dev --background
```

Manage the background server with `astro dev stop`, `astro dev status`, and `astro dev logs`.

## Documentation

Full documentation: https://docs.astro.build

Consult these guides before working on related tasks:

- [Adding pages, dynamic routes, or middleware](https://docs.astro.build/en/guides/routing/)
- [Working with Astro components](https://docs.astro.build/en/basics/astro-components/)
- [Using React, Vue, Svelte, or other framework components](https://docs.astro.build/en/guides/framework-components/)
- [Adding or managing content](https://docs.astro.build/en/guides/content-collections/)
- [Adding styles or using Tailwind](https://docs.astro.build/en/guides/styling/)
- [Supporting multiple languages](https://docs.astro.build/en/guides/internationalization/)

## Site Map

This is the documentation site of saQut 2, a statically typed systems language
for Linux x86-64. Content lives under `src/content/docs/` as Markdown/MDX with
Starlight frontmatter (`title`, `description`). The site is bilingual: English at
`/<slug>/`, Turkish at `/tr/<slug>/`. Both languages change together.

Keep this map and the sidebar in `astro.config.mjs` current in the same change
that adds, renames or removes a page.

The sidebar in `astro.config.mjs` is the list of pages and their order. Each entry is
`page(slug, English label, Turkish label)`.

| Group | Slugs |
|---|---|
| (home) | index |
| Introduction | what-is-saqut, getting-started, hello-world, editor-setup, roadmap |
| Basics | program, variables, data-types, numbers, decimal, bool, text, operators, type-casting |
| Decisions and Loops | if-else, conditions, switch, while-loop, for-loop, for-in, break-continue, yield |
| Organizing Code | functions, arrays, strings, structs, enums, optional, errors, lambdas, classes, generics, modules, c-libraries |
| Many Jobs at Once | threads, spawn, channels, on-message, sending-values, locks, thread-mistakes, what-stops-when, memory |
| Command Line | cli |
| Standard Library | string-members, array-members, map, thread-members, math, random, thread-module, memory-module, fs, todo-list, path, buffer, standard-streams, encoding, json, csv, xml, config, regex, serialize, hash, openssl, zlib, sqlite, url, net, http, os, sys, terminal, time, process, cli-module, log |

When a page is renamed or removed, add its old address to `src/redirects.json`, so that search
results do not end in a 404.

## Code examples

Every saQut block on a published page must compile:

```
python3 scripts/check-examples.py --saqut /path/to/saqut
```

Pages are for a reader who is learning to program for the first time: what it is for,
the smallest working example, line by line, a realistic example, a common mistake with the
real message, an exercise with a hidden answer.

Examples run in their own temporary directory and use relative paths only; `removeAll` only on a
directory the example made. A `text input` block before the result is the standard input, a
`text stderr` block after it is the expected standard error.

A saQut block (tagged `saqut`) is followed by `text output`, `text error`
or `text panic` with the expected result. The words `silent`, `fragment`,
`module`, `title="x.sqt"` and `exit=N` are described at the top of the script.
Use `fragment` only when a block cannot stand alone; the script lists them.
One page covers one subject: a working example first, then the rule.

## Reference sections

Every module page has `## Reference` (`## Başvuru` under `tr/`) between its short introduction
and its scenarios. Every export has a `###` heading there, a method `#### Type.method`. The
`saqut signature` blocks are written by the script; descriptions are written by hand.

A new module in `std/`: add its page in both languages with both sections and the headings, map it
in `PAGES` if the page has another name, add it to the sidebar (`npm run build` adds it to `llms.txt`), then run
the two commands below. `--check` fails while a module has no reference. Run them after any change
in `std/` or on such a page:

```
python3 scripts/reference.py --write <module>
python3 scripts/reference.py --check
```

## Facts

The compiler repository (branch `v2`) is the source: `docs/LANGUAGE-SUMMARY.md`,
`DECISIONS.md`, `README.md`, `std/*.sqt`. A decision is not an implementation:
describe only what runs.

- Show `saqut run file.sqt`. The command line is changing: other commands belong to `cli`.
- What the compiler does not have yet goes only on a page with `upcoming: true` in its
  frontmatter. That flag adds the notice and the menu badge; `check-examples.py
  --upcoming` shows when its examples start to work. Then delete the flag and add results.
- Do not write an output you have not seen or that the decisions do not fix.
- Do not document TLS (HTTPS), compression or IPC; only the one "later" sentence on `roadmap`.
- No speed claims and no benchmark numbers.
- No personal names, e-mail addresses or user paths.

## Tone

Professional, technical and calm. Describe, do not advertise. State what a
feature costs as well as what it gives. Do not anthropomorphize the compiler.
