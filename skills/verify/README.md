# verify

The user's verification habits, one rule per line.

## Rules
- No example unit tests.
- Tests: integration, end-to-end, property.
- Real data, recorded as fixtures; mock only when real is impossible.
- Never write to production.
- Good tests first, then fewest.
- Each test catches a distinct bug.
- Formal checks: where bugs cost most, tests reach least.
- TLA+: concurrency, ordering.
- Lean: must hold at every size.
- Code-level verifier exists: preferred over Lean.
- New formal check: AI decides, reports cost.
- Stuck proof: stops after three approaches, reports the gap.
- Every check shown failing on broken code.
- Counterexamples replayed on real code.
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
