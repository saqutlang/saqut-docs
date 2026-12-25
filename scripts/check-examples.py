#!/usr/bin/env python3
"""Compile and run every saQut code block under src/content/docs.

A saQut block is a fence tagged `saqut` (`c` and `sqt` are refused, so no block goes unchecked). The block that runs must be
followed (only blank lines and prose without another fence in between) by the
expected result:

    ```text output     exact standard output
    ```text error      compile fails; every non-empty line appears in the message
    ```text panic      exit code 101 (or exit=N); every non-empty line appears in the message

Each block runs in its own temporary directory, so examples may write files there. Two more
fences belong to an example:

    ```text input      before the result: the standard input of the program (else it is empty)
    ```text stderr     after an `output` result: the exact standard error (else none)

Words after the language on a saQut fence:

    title="x.sqt"      file name to run under (default main.sqt)
    exit=N             expected exit code of an `output` block (default 0)
    silent             runs, prints nothing, needs no result block
    module             helper file (needs title=), written next to the next runnable block
    fragment           not compiled; listed in the report
    signature          the signatures of a reference entry (scripts/reference.py); not compiled

Pages with `draft: true` are not published and are not checked; they are listed.

Pages with `upcoming: true` describe what the compiler does not have yet. Their blocks are
counted as waiting and not run. `--upcoming` runs them too and lists the ones that pass, so
that after a feature ships the flag can be removed and the examples checked. A waiting block
without a result block passes there if it compiles and exits with code 0; it needs an
expected result before the flag is removed.

Usage: scripts/check-examples.py [--saqut PATH] [--docs DIR] [--jobs N]
The compiler can also be given with the SAQUT environment variable.
"""
import argparse
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path

WRONG_LANGS = {"c", "sqt"}
RESULT_KINDS = {"output", "error", "panic"}
FENCE = re.compile(r"^([ \t]*)(`{3,}|~{3,})[ \t]*(.*)$")


@dataclass
class Block:
    page: str
    line: int
    lang: str
    flags: dict
    code: str


@dataclass
class Case:
    block: Block
    result: Block = None
    waiting_page: bool = False
    modules: list = field(default_factory=list)
    stdin: str = ""
    stderr: str = ""


def parse_info(info):
    try:
        words = shlex.split(info)
    except ValueError:
        words = info.split()
    lang = words[0] if words else ""
    flags = {}
    for word in words[1:]:
        key, _, value = word.partition("=")
        flags[key] = value
    return lang, flags


def blocks_of(page, text):
    lines = text.split("\n")
    i = 0
    while i < len(lines):
        opening = FENCE.match(lines[i])
        if not opening:
            i += 1
            continue
        indent, fence, info = opening.groups()
        body = []
        start = i + 1
        i += 1
        while i < len(lines):
            stripped = lines[i].strip()
            if stripped.startswith(fence) and set(stripped) == {fence[0]}:
                break
            line = lines[i]
            body.append(line[len(indent):] if line.startswith(indent) else line.lstrip())
            i += 1
        else:
            raise ValueError(f"{page}:{start}: code fence is never closed")
        i += 1
        lang, flags = parse_info(info)
        yield Block(page, start, lang, flags, "\n".join(body) + "\n")


def has_flag(text, name):
    parts = text.split("---", 2)
    return text.startswith("---") and len(parts) == 3 and re.search(rf"^{name}:\s*true\s*$", parts[1], re.M) is not None


def collect(docs):
    cases, fragments, drafts, problems = [], [], [], []
    for path in sorted(docs.rglob("*")):
        if path.suffix not in (".md", ".mdx"):
            continue
        page = str(path.relative_to(docs))
        text = path.read_text(encoding="utf-8")
        if has_flag(text, "draft"):
            drafts.append(page)
            continue
        try:
            blocks = list(blocks_of(page, text))
        except ValueError as error:
            problems.append(str(error))
            continue
        modules, waiting, last = [], None, None
        upcoming = has_flag(text, "upcoming")

        def missing(case):
            if upcoming:
                case.waiting_page = True
                cases.append(case)
                return
            problems.append(f"{page}:{case.block.line}: no expected result (add a `text output|error|panic` block, "
                            "or mark the block `silent` or `fragment`)")

        for block in blocks:
            kinds = RESULT_KINDS & block.flags.keys()
            if block.lang == "text" and "input" in block.flags:
                if waiting is None:
                    problems.append(f"{page}:{block.line}: input block without a saQut block before it")
                else:
                    waiting.stdin = block.code
                continue
            if block.lang == "text" and "stderr" in block.flags:
                if last is None:
                    problems.append(f"{page}:{block.line}: stderr block without an output block before it")
                else:
                    last.stderr, last = block.code, None
                continue
            if block.lang == "text" and kinds:
                if waiting is None:
                    problems.append(f"{page}:{block.line}: result block without a saQut block before it")
                else:
                    waiting.result = block
                    waiting.waiting_page = upcoming
                    cases.append(waiting)
                    last = waiting if "output" in kinds else None
                    waiting = None
                continue
            if waiting is not None:
                missing(waiting)
                waiting = None
            if block.lang in WRONG_LANGS:
                problems.append(f"{page}:{block.line}: tag saQut code `saqut`, not `{block.lang}`")
            if block.lang != "saqut":
                continue
            last = None
            if "signature" in block.flags:
                continue
            if "fragment" in block.flags:
                fragments.append(f"{page}:{block.line}")
            elif "module" in block.flags:
                if not block.flags.get("title"):
                    problems.append(f"{page}:{block.line}: a `module` block needs title=")
                modules.append(block)
            else:
                case = Case(block, modules=modules, waiting_page=upcoming)
                modules = []
                if "silent" in block.flags:
                    cases.append(case)
                else:
                    waiting = case
        if waiting is not None:
            missing(waiting)
        for block in modules:
            problems.append(f"{page}:{block.line}: `module` block is not followed by a runnable block")
    return cases, fragments, drafts, problems


def run(case, saqut, timeout):
    """Returns None when the block behaves as the page says, else a failure message."""
    where = f"{case.block.page}:{case.block.line}"
    name = case.block.flags.get("title") or "main.sqt"
    with tempfile.TemporaryDirectory() as directory:
        for block in case.modules + [case.block]:
            target = Path(directory, block.flags.get("title") or name)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(block.code, encoding="utf-8")
        try:
            done = subprocess.run([saqut, "run", name], cwd=directory, capture_output=True, text=True, input=case.stdin,
                                  errors="replace", timeout=timeout)
        except subprocess.TimeoutExpired:
            return f"{where}: did not finish in {timeout} s"

    got = f"  exit code {done.returncode}\n  stdout: {done.stdout!r}\n  stderr: {done.stderr!r}"
    kind = next(iter(RESULT_KINDS & case.result.flags.keys()), "output") if case.result else "output"
    if case.result is None and case.waiting_page:
        return None if done.returncode == 0 else f"{where}: does not run, got\n{got}"
    if kind == "output":
        expected = case.result.code if case.result else ""
        code = int(case.block.flags.get("exit", 0))
        if done.returncode != code or done.stdout != expected or done.stderr != case.stderr:
            return f"{where}: expected exit code {code} and stdout {expected!r} and stderr {case.stderr!r}, got\n{got}"
        return None
    # A panic in a spawned thread leaves the exit code of the program: the page says so with exit=N.
    panic_code = int(case.block.flags.get("exit", 101))
    if (done.returncode != panic_code) if kind == "panic" else (done.returncode in (0, 101)):
        return f"{where}: expected a {kind}, got\n{got}"
    message = done.stdout + done.stderr
    wanted = [line.strip() for line in case.result.code.split("\n") if line.strip()]
    absent = [line for line in wanted if line not in message]
    if not wanted or absent:
        return f"{where}: {kind} message lacks {absent or 'any expected line'}, got\n{got}"
    return None


def main():
    root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description="Compile and run the saQut blocks of the documentation.")
    parser.add_argument("--saqut", default=os.environ.get("SAQUT", "saqut"))
    parser.add_argument("--docs", type=Path, default=root / "src" / "content" / "docs")
    parser.add_argument("--jobs", type=int, default=4)
    parser.add_argument("--timeout", type=int, default=30)
    parser.add_argument("--upcoming", action="store_true", help="also run the blocks of `upcoming` pages")
    args = parser.parse_args()

    saqut = shutil.which(args.saqut)
    if not saqut:
        sys.exit(f"compiler not found: {args.saqut} (use --saqut or SAQUT)")
    saqut = str(Path(saqut).resolve())

    cases, fragments, drafts, problems = collect(args.docs)
    waiting = [case for case in cases if case.waiting_page]
    cases = [case for case in cases if not case.waiting_page]
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        failures = [f for f in pool.map(lambda case: run(case, saqut, args.timeout), cases) if f]
        if args.upcoming:
            results = list(zip(waiting, pool.map(lambda case: run(case, saqut, args.timeout), waiting)))
            for title, failed in (("Waiting blocks that pass now", False), ("Waiting blocks that still fail", True)):
                found = [f"{c.block.page}:{c.block.line}" for c, failure in results if bool(failure) == failed]
                print(f"{title}: {len(found)}")
                for item in found:
                    print(f"  {item}")

    for title, items in (("Fragments (not compiled)", fragments), ("Draft pages (not checked)", drafts),
                         ("Page problems", problems), ("Failed examples", failures)):
        if items:
            print(f"{title}: {len(items)}")
            for item in items:
                print(f"  {item}")
    print(f"{len(cases)} run, {len(cases) - len(failures)} passed, {len(failures)} failed, "
          f"{len(problems)} page problems, {len(fragments)} fragments, {len(drafts)} draft pages, "
          f"{len(waiting)} waiting (upcoming pages)")
    sys.exit(1 if failures or problems else 0)


if __name__ == "__main__":
    main()
