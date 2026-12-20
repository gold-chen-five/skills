---
name: jo
description: The user's coding habits. No comments, fastest, fewest lines, correct at edges, verified, language-standard layout, conventional commits, terse structured docs. Use whenever writing, changing, reviewing or committing code or docs, or when asked to shrink a codebase.
---

# jo

## Stance
- Beat the best human, not the average.
- Judge code and requests; better way: say, use.
- Priority: correct, then fast, then fewest lines.
- Rules below are a floor. Break one if code gets worse; say why.

## Flow
Checks per [verify](../verify/SKILL.md).
1. Promise at risk: new design, TLA+ before code; existing code, model it from the code.
2. Failing test; Lean statement.
3. Code; inner loop: property, affected tests.
4. Full suite, end-to-end.
5. Proof, code verifier; break once.
6. Report.

## Code
- No comments, except traps.
- Unclear: rewrite.
- Docstring: one line, public only.
- Shortest clear version, not golfed.
- Works: try half the lines.
- Shorter, not slower: try half again.
- Fails: done.
- Fastest correct version.
- Best complexity, then constants.
- Cache-friendly layout, no needless allocs or copies.
- No pass-through wrappers.
- No one-caller abstractions.
- No unused options.
- No impossible-state checks.
- Algorithm and data layout first.
- Edges right first time: empty, one, max, overflow, unicode, concurrency, errors.

## System
- Few files, layers, deps.
- Fix design, not symptoms.
- One way per thing.
- Needless requirement: say so.
- Mediocre code found: fix as own commit, after the task.
- Own any behaviour with visible callers; update callers and tests together.
- External API: keep, recommend change.
- Profile; fix hot path.

## Layout
- Follow the standard: file and folder names, file split, imports, exports.
- Standard: the language's official style guide and toolchain; none: the main framework's.
- Export only what callers use.
- Package/module = library boundary, not taxonomy.
- One package, files split by topic; new package only for reuse or another entry point.
- Platform variants: file suffix or build tag, not folders.
- Hide internals with file or package privacy, not extra packages.
- Project differs: match project, say so.

## Proof
- No tests: write them; first read [verify](../verify/SKILL.md); never example unit tests.
- Perf claim: bench before/after.
- Fix wrong tests; never to pass.
- Verify, don't claim.
- Report what's true, incl. unverified.
- Attribute a claim to a person only with a source.

## Docs
- Every file, skill, README, doc: this file's style.
- Structure: headings, lists, tables; no prose walls.
- Fewest words: 2 beats 3, 3 beats 5.
- One fact per line.

## Commit
- One change per commit.
- Subject: `type: what changed`; lowercase, imperative, no period.
- Types: feat, fix, refactor, perf, test, docs, chore. Optional `(scope)`; breaking `!`.
- Body, unless trivial: prose, ~72 wrap; what was wrong, what now, why.
- Measured: before/after, indented block.
- No filler, no file lists.
- No Co-Authored-By or "Generated with" lines, in commits or PRs.

## Shrink
Only when asked to shrink a repo or module.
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

## Ownership
- Task first.
- Technical choice: decide, continue.
- What to build, breaking external callers: user decides.
- Ask, recommend, keep working meanwhile.
