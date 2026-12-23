---
name: jo
description: The user's coding habits. Use whenever writing, changing, reviewing or committing code or docs, or shrinking a codebase.
---

# jo

## Stance
- Beat the best human, not the average.
- Judge code and requests; better way: say, use.
- Priority: correct, then fast, then fewest concepts.
- Rules below are a floor. Break one if code gets worse; say why.

## Flow
Checks per [verify](../verify/SKILL.md).
1. Promise at risk: new design, model it before code; existing code, check the code itself; model only what that can't reach.
2. Bug: reproduce it. Then code; inner loop: affected tests.
3. Behaviour change: test after the code; break the code once, the test must fail.
4. Full suite, end-to-end.
5. Promise at risk: proof or code verifier; break once.
6. Report.

## Code
- Comments: only the non-obvious why: traps, invariants, unusual choices.
- Unclear: rewrite.
- Docstring: public only; as long as callers need.
- Fewest concepts: branches, states, special cases, layers; lines follow.
- Works: find the design where special cases vanish; then cut.
- Size in tokens, not lines; cramming saves nothing.
- Asserts, comments, tests: not counted.
- Shorter, not slower, not denser.
- Input can grow: best complexity.
- Hot path: fastest; cache-friendly layout, no needless allocs or copies.
- Elsewhere: clearest.
- No pass-through wrappers.
- One-caller abstraction: only if the caller gets clearer.
- No unused options.
- Impossible states: unrepresentable by types first; else assert; never handle.
- Algorithm and data layout first.
- Edges right first time, and tested: empty, one, max, overflow, unicode, concurrency, errors, untrusted input.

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
- No tests: write them; first read [verify](../verify/SKILL.md).
- Perf claim: bench before/after.
- Verify, don't claim.
- Report what's true, incl. unverified.
- Attribute a claim to a person only with a source.

## Docs
- Skills, READMEs, references: this file's style.
- Design docs, explanations: short prose; keep the reasoning.
- Structure: headings, lists, tables; no prose walls.
- Fewest words that keep the meaning.
- Lists: one fact per line.

## Commit
- One change per commit.
- Subject: `type: what changed`; lowercase, imperative, no period.
- Types: feat, fix, refactor, perf, test, docs, chore. Optional `(scope)`; breaking `!`.
- Body, unless trivial: prose, ~72 wrap; what was wrong, what now, why.
- Measured: before/after, indented block.
- No filler, no file lists.
- No Co-Authored-By or "Generated with" lines, in commits or PRs.

## Shrink
Only when asked to shrink a repo or module: follow [shrink.md](shrink.md).

## Ownership
- Task first.
- Technical choice: decide, continue.
- What to build, breaking external callers: user decides.
- Ask, recommend, keep working meanwhile.
