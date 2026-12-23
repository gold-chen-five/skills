# jo

The user's coding habits: only what a strong model doesn't already do.

## Rules
- Design: TLA+ only when machines must agree without one shared database and a mistake costs data or money.
- Code: correct, then fast, then simple; bad input rejected at public functions.
- Tests: a bug fix gets a test that fails without it; a refactor gets tests first.
- Commits: `feat: ...`, `fix: ...`; no AI co-author.
- Docs: structured, fewest words.

## Shrink
On request: cut dead code and duplicates from a repo or module, same behaviour. Stops when cuts get small; reports bugs found.

## Use
- Loads itself when writing, changing, reviewing, committing code or docs.
- `/jo`: call by name.
