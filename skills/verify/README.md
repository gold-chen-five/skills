# verify

The user's verification habits, one rule per line.

## Rules
- Always rules: no exceptions; the rest are defaults, broken only with a reason.
- Tests: property, integration, end-to-end, differential.
- Example tests: only for edges, spec vectors, known failing inputs.
- Real data, recorded as fixtures; mock only when real is impossible.
- Never write to production.
- Good tests first, then fewest.
- Each test catches a distinct bug.
- Formal checks: where bugs cost most, tests reach least.
- Tool: strongest that fits, closest to the real code.
- TLA+: concurrent design; schedule explorer: concurrent code.
- Must hold at every size: verifier on the code, else Lean.
- New formal check: AI decides, reports cost.
- Stuck proof: stops when attempts rule nothing out, reports the gap.
- Every check shown failing on broken code.
- Counterexamples replayed on real code; bugs reproduced before the fix.
- Lean: no `sorry`, `native_decide`, custom axioms.
- Bugs: AI fixes, own commit; design trade-offs, broken callers: asks.
- Honest report, sized to the change: unproved, mocked, listed.

## Prune
On request: rewrite a bloated test suite to these rules.
- Same behaviour checked: coverage and killed mutants not lower.
- Example units: rewritten as property, integration, end-to-end tests.
- Redundant tests: merged or deleted.
- Each group: own commit; fails check: reverted.
- Bugs, wrong tests: fixed after, own commits.

## Sync
On request or when covered code drifted: bring formal checks back in line.
- Reads every commit to covered code since last sync.
- Updates specs from the code, never to pass.
- Each check: in sync, updated, bug or blocked.
- Bugs: fixed after, own commit.

## Use
- Loads itself when testing, verifying, proving code.
- `/verify`: call by name.
- `/verify prune`: prune a test suite.
- `/verify sync`: resync formal checks.
