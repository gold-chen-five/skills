# prune

Rewrite a test suite to SKILL.md; nothing checked is lost.

## Baseline
- Count, lines, runtime, line and branch coverage.
- Mutants each test kills.
- No mutation tool: coverage only; say it's weaker.

## Pin
- New suite kills every mutant the old one did.
- Coverage not lower.
- Clearly slower: rework; still slower: list.

## Each test
- Keep: meets SKILL.md.
- Rewrite: example units to property, integration, end-to-end.
- Merge: many tests, one behaviour.
- Delete: kills no unique mutant.
- Pure logic cluster: Lean proof plus differential test.
- Mocks: real data where possible.
- Flaky: make deterministic, or list.

## Steps
- Replacement first; delete old after pin passes.
- One behaviour group per commit; fails pin: revert, list.
- Wrong behaviour asserted: the requirement decides; fix the wrong side, own commit.
- Bug found: keep behaviour until pruned; then fix, own commit.
- Large suite: one worktree per module, parallel agents.

## Report
Before/after count, lines, runtime, coverage, mutants killed; bugs fixed; gaps.
