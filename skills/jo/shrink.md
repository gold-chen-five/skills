# shrink

Cut a repo or module to fewest source lines, same behaviour.

- Same behaviour, every feature kept.
- Count source code only: not comments, blanks, tests.
- Baseline: lines (tokei/cloc), tests, bench.
- Pin behaviour: diff old vs new on many random inputs.
- Target: as small as possible, not golfed. Half is a checkpoint, not a goal.
- Hunt: dead code, duplicates, reinvented stdlib, needless deps, unused config.
- Layout off standard: migrate, own commit.
- Docs off style: rewrite, own commit.
- List candidates, lines saved each, biggest first.
- Large repo: one worktree per module, parallel agents.
- Each cut: affected tests, diff touched code.
- Each module: full tests, bench; slower: revert.
- Module fails: bisect, revert the cut.
- Bug found: keep behaviour until shrunk; then fix, own commit.
- Keep cutting until no cut passes.
- Stuck: redesign the module, then cut again.
- Report: lines before/after per module, bugs fixed.
