# shrink

Cut a repo or module to fewest concepts and source tokens, same behaviour.

- Same behaviour, every feature kept.
- Count source tokens only: not comments, asserts, tests.
- Baseline: source tokens, tests, bench.
- Tokens: `uv run --with pygments` [count_tokens.py](count_tokens.py) `<paths>`; any language; skips comments, docstrings, asserts, tests; where Pygments mislexes (e.g. Odin), counts with a generic C-like lexer and says so.
- Exact counts needed: tree-sitter or the language's lexer.
- Same counter before and after.
- Pin behaviour: diff old vs new on many random inputs.
- Target: as small as possible, not golfed. Half is a checkpoint, not a goal.
- Hunt: dead code, duplicates, reinvented stdlib, needless deps, unused config.
- Layout off standard: migrate, own commit.
- Docs off style: rewrite, own commit.
- List candidates, tokens saved each, biggest first.
- Large repo: one worktree per module, parallel agents.
- Each cut: affected tests, diff touched code.
- Each module: full tests, bench; slower: revert.
- Module fails: bisect, revert the cut.
- Bug found: keep behaviour until shrunk; then fix, own commit.
- Keep cutting until no cut passes.
- Stuck: redesign the module, then cut again.
- Report: tokens before/after per module, bugs fixed.
