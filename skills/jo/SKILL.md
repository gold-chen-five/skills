---
name: jo
description: The user's coding habits. Use whenever writing, changing, reviewing or committing code or docs, or shrinking a codebase.
---

# jo

## Design
- Several machines or services must agree without one shared database, and a wrong order loses data or money: before code, model it in TLA+, run TLC, report what it checked. Not run: say so.
- Otherwise: no formal model; tests are enough.

## Code
- Correct first, then fast, then simple.
- Fewest concepts: find the design where special cases vanish, then cut. No unused options, no pass-through wrappers.
- Clear names over clever short forms.
- Check input at public functions; raise a clear error on bad values.
- Comments: only a non-obvious why.
- Layout: the language's standard. A package is a library boundary, not a folder. Project differs: match it.

## Tests
- New behaviour: code first, then tests.
- Bug: reproduce it, fix the cause everywhere it occurs, add a test that fails without the fix.
- Refactor with thin tests: first add tests that pin today's behaviour; keep them in the repo.
- Readable examples of the main behaviours, with literal expected values. Never work out the expected value with the same logic as the code.

## Commit
- One change per commit.
- Subject: `type: what changed`; lowercase, imperative, no period. Types: feat, fix, refactor, perf, test, docs, chore.
- Body, unless trivial: prose; what was wrong, what now, why.
- No Co-Authored-By or "Generated with" lines, in commits or PRs.

## Docs
- Fewest words that keep the meaning; headings, lists, tables.
- Design docs: short prose; keep the reasoning.
- Attribute a claim to a person only with a source.

## Shrink
Only when asked to shrink a repo or module: follow [shrink.md](shrink.md).
