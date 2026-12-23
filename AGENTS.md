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

| Slug | Page |
|------|------|
| (index) | Home / Ana Sayfa |
| what-is-saqut | What is saQut / saQut Nedir |
| getting-started | Installation / Kurulum |
| hello-world | First Program / İlk Program |
| coming-in-alpha-1 | Coming in alpha.1 / alpha.1 ile gelecekler |

### Draft pages

Pages with `draft: true` still describe saQut 1. They are not published, not in
the sidebar and not checked. Do not copy a statement from them without running
it. Remove the flag only after the page is rewritten:

variables, data-types, nullable-types, operators, type-casting, if-else, switch,
loops/for-loop, loops/while-loop, loops/do-while-loop, functions, structs,
arrays, strings, enums, error-handling, modules, what-is-programming,
tutorial-task-tracker, builtin-functions, stdlib-math, compiler-errors,
garbage-collection, editor-setup.

## Code examples

Every saQut block on a published page must compile:

```
python3 scripts/check-examples.py --saqut /path/to/saqut
```

A saQut block (`c`, `sqt` or `saqut`) is followed by `text output`, `text error`
or `text panic` with the expected result. The words `silent`, `fragment`,
`module`, `title="x.sqt"` and `exit=N` are described at the top of the script.
Use `fragment` only when a block cannot stand alone; the script lists them.
One page covers one subject: a working example first, then the rule.

## Facts

The compiler repository (branch `v2`) is the source: `docs/LANGUAGE-SUMMARY.md`,
`DECISIONS.md`, `README.md`, `std/*.sqt`. A decision is not an implementation:
describe only what runs.

- Show only `saqut run file.sqt`. The command line is going to change.
- Do not document as existing: `decimal`, `fs`, `path`, `stdin`, `stdout`,
  `utf8`, `latin1`, `os`, `sys`, `terminal`, `time`, `process`, new CLI commands.
  They are listed on `coming-in-alpha-1`.
- Make no promise about networking, crypto, TLS, compression, IPC, JSON, XML or HTTP.
- No speed claims and no benchmark numbers.
- No personal names, e-mail addresses or user paths.

## Tone

Professional, technical and calm. Describe, do not advertise. State what a
feature costs as well as what it gives. Do not anthropomorphize the compiler.
