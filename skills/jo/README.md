# jo

The user's coding habits, one rule per line.

## Rules
- Flow: design check, failing test, code, full suite, proof.
- No comments, except traps.
- Correct, then fast, then short.
- Works: halve it; repeat until a cut fails or slows.
- Edges right first time; tests run; honest report.
- Standard layout; package = library, not folder.
- Conventional commits: `feat: ...`, `fix: ...`.
- Docs: structured, fewest words.

## Shrink
On request: cut a repo or module to fewest source lines.
- Same behaviour, every feature kept.
- Each cut: diffed on random inputs, own commit.
- Each module: full tests pass, no slower.
- Off-standard layout: migrated, own commit.
- Off-style docs: rewritten, own commit.
- Bugs found: fixed after the shrink, own commit.

## Use
- Loads itself when writing, changing, reviewing, committing code or docs.
- `/jo`: call by name.
