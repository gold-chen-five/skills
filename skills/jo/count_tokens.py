import os
import re
import sys

from pygments.lexers import get_lexer_for_filename
from pygments.token import Comment, Punctuation, String, Operator
from pygments.util import ClassNotFound

ASSERTS = {"assert", "debug_assert", "assert_eq", "assert_ne", "debug_assert_eq", "debug_assert_ne", "static_assert", "_Static_assert", "invariant"}
TEST = re.compile(r"(^|/)(tests?|spec|__tests__)/|(^|/)test_[^/]*$|_test\.\w+$|\.(test|spec)\.\w+$")
OPEN, CLOSE = set("([{"), set(")]}")


def count(path):
    try:
        lexer = get_lexer_for_filename(path, stripnl=False)
    except ClassNotFound:
        return None
    with open(path, encoding="utf-8", errors="replace") as f:
        src = f.read()
    n, depth, start, skip = 0, 0, True, False
    for kind, val in lexer.get_tokens(src):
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
    return n


def files(paths):
    for p in paths:
        if os.path.isfile(p):
            yield p
        for root, dirs, names in os.walk(p):
            dirs[:] = sorted(d for d in dirs if not d.startswith("."))
            yield from (os.path.join(root, n) for n in sorted(names))


def main():
    total = 0
    for path in files(sys.argv[1:] or ["."]):
        if TEST.search(path.replace(os.sep, "/")):
            continue
        n = count(path)
        if n:
            print(f"{n}\t{path}")
            total += n
    print(f"{total}\ttotal")


if __name__ == "__main__":
    main()
