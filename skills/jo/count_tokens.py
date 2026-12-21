import os
import re
import sys

from pygments.lexers import get_lexer_for_filename
from pygments.token import Comment, Error, Name, Number, Operator, Punctuation, String, Text
from pygments.util import ClassNotFound

ASSERTS = {"assert", "debug_assert", "assert_eq", "assert_ne", "debug_assert_eq", "debug_assert_ne", "static_assert", "_Static_assert", "invariant"}
TEST = re.compile(r"(^|/)(tests?|spec|__tests__)/|(^|/)test_[^/]*$|_test\.\w+$|\.(test|spec)\.\w+$")
OPEN, CLOSE = set("([{"), set(")]}")
# Pygments maps some extensions to an unrelated language (.odin to the openEHR ODIN lexer) and then
# emits Error tokens for most of the file; past this share of Error tokens the generic lexer counts instead.
MISLEXED = 0.05
GENERIC = re.compile(r"""
 (?P<ws>\s+) | (?P<cm>//[^\n]*|/\*.*?\*/) |
 (?P<str>"(?:\\.|[^"\\\n])*"|`[^`]*`|'(?:\\.|[^'\\\n])+') |
 (?P<num>0[xXbBoO][0-9a-fA-F_]+|\d[\d_]*(?:\.\d[\d_]*)?(?:[eE][+-]?\d+)?) |
 (?P<id>[A-Za-z_#@$][A-Za-z_0-9]*) |
 (?P<op>\.\.[<=.]|<<=|>>=|&&=|\|\|=|::|:=|->|=>|<<|>>|&&|\|\||\.\.|\+\+|--|[-+*/%&|~^<>=!]=|[-+*/%&|~^<>=!?:]) |
 (?P<punct>.)
""", re.S | re.X)
KINDS = {"ws": Text, "cm": Comment, "str": String, "num": Number, "id": Name, "op": Operator, "punct": Punctuation}


def generic(src):
    """C-like tokens: // and /* */ comments, quoted strings, numbers, names, operators."""
    for m in GENERIC.finditer(src):
        yield KINDS[m.lastgroup], m.group()


def count(path):
    """Source tokens of a file and whether the generic lexer counted them; None if no lexer knows the file."""
    try:
        lexer = get_lexer_for_filename(path, stripnl=False)
    except ClassNotFound:
        return None
    with open(path, encoding="utf-8", errors="replace") as f:
        src = f.read()
    if "\0" in src:  # binary under a source extension, such as compiled .go or terminfo .js
        return None
    tokens = [t for t in lexer.get_tokens(src) if t[1].strip()]
    fallback = sum(k in Error for k, _ in tokens) > MISLEXED * len(tokens)
    n, depth, start, skip = 0, 0, True, False
    for kind, val in generic(src) if fallback else lexer.get_tokens(src):
        # C lexers tag #include and #define as Comment.Preproc: they are code.
        if (kind in Comment and kind not in Comment.Preproc and kind not in Comment.PreprocFile) or kind in String.Doc:
            continue
        if not val.strip():
            if "\n" in val and depth == 0:
                start, skip = True, False
            continue
        if start:
            skip, depth, start = val.rstrip("!") in ASSERTS, 0, False
        if skip:
            if kind in Punctuation or kind in Operator:
                depth = max(0, depth + sum(c in OPEN for c in val) - sum(c in CLOSE for c in val))
        else:
            n += 1
    return n, fallback


def files(paths):
    for p in paths:
        if os.path.isfile(p):
            yield p
        for root, dirs, names in os.walk(p):
            dirs[:] = sorted(d for d in dirs if not d.startswith("."))
            yield from (os.path.join(root, n) for n in sorted(names))


def main():
    total, generic_files = 0, 0
    for path in files(sys.argv[1:] or ["."]):
        if TEST.search(path.replace(os.sep, "/")):
            continue
        r = count(path)
        if r and r[0]:
            print(f"{r[0]}\t{path}")
            total += r[0]
            generic_files += r[1]
    print(f"{total}\ttotal")
    if generic_files:
        print(f"{generic_files} files mislexed by Pygments, counted by the generic C-like lexer", file=sys.stderr)


if __name__ == "__main__":
    main()
