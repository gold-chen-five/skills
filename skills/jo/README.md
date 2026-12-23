# jo

The user's coding habits, one rule per line.

## Rules
- Flow: design check, code, tests, full suite, proof.
- Comments: non-obvious why only.
- Correct, then fast, then short; hot path fastest, elsewhere clearest.
- Fewest concepts: special cases designed away; size in tokens, not lines.
- Impossible states: types, else asserts.
- Edges right first time; tests run; honest report.
- Standard layout; package = library, not folder.
- Conventional commits: `feat: ...`, `fix: ...`.
- Docs: structured, fewest words; design docs keep the reasoning.

## Shrink
On request: cut a repo or module to fewest concepts and tokens.
- Same behaviour, every feature kept.
- Size: tokens, via `count_tokens.py`; cramming doesn't count.
- Each cut: diffed on random inputs, own commit.
- Each module: full tests pass, no slower.
- Off-standard layout: migrated, own commit.
- Off-style docs: rewritten, own commit.
- Bugs found: fixed after the shrink, own commit.

## Use
- Loads itself when writing, changing, reviewing, committing code or docs.
- `/jo`: call by name.
