---
name: verify
description: Verification habits. Integration, end-to-end, property tests on real data; no example unit tests; targeted formal checks (TLA+, Lean, code verifiers). Use when testing, verifying or proving code, or to prune tests or resync proofs.
---

# verify

## Stance
- Good tests first, then fewest; never cut one that catches a unique bug.
- Test as users run it; assert behaviour, not implementation.
- A check never seen failing proves nothing.
- Tests cost tokens every run: no filler.

## Tests
- No example unit tests; use integration, end-to-end, property, differential.
- Integration: real parts wired: DB, queue, files, network.
- End-to-end: entry point to output.
- Keep a test only if: behaviour broken, it fails; internals changed, it passes.
- One behaviour per test; failure message names the bug.
- Expected value: from the requirement, never the code under test.
- Errors: assert the type, not the message.
- Edges: empty, one, max, overflow, unicode, concurrency, errors.
- Deterministic: seeded random, no sleeps.
- One property test over many examples; one end-to-end path over many mocked units.
- New behaviour: extend a test first; overlaps: merge.
- Proved or verified: no example tests.
- Inner loop: affected tests; full suite before commit; output failures only.
- Low-value tests in touched code: delete or rewrite; whole suite: suggest prune.

## Data
- Real first: production samples, files, services (local, container, sandbox, test account).
- Secrets, PII: anonymize, keep shape.
- Mock only if real is impossible: paid, destructive, unreachable, unrepeatable.
- Mocks: at the system edge, captured from real; reason in report.

## Formal
- Target: a promise where a break harms users and tests rarely reach; strongest, not easiest.
- Typical: races, retries, locks, ordering, state machines, parsers, unsafe code, core algorithms.
- No such promise touched: tests only; say so.
- New check: decide; report target, tool, cost. Existing: rerun freely.
- Concurrency, ordering: TLA+ (TLC, Apalache).
- Holds at every size: Lean 4, plus differential test against the code.
- Code-level verifier exists (Kani, Verus, CBMC, Dafny): prefer it over Lean.
- None fits: property tests on real code, never a hand model.
- Spec maps to code: same names, same atomic steps, constants from real config.
- Bounds, assumptions: stated.
- TLA+: safety, liveness, deadlock.
- Break the guarded code once; the check must fail.
- TLA+ counterexample: replay on real code; no repro: model wrong until shown.
- Never weaken a property or test to pass.
- Lean axioms: only `propext`, `Classical.choice`, `Quot.sound`; never `sorry`, `native_decide`, `Lean.ofReduceBool`.
- Pinned toolchain; one fast command reruns it.
- Property, harm: one plain sentence each; counterexample: steps in the code's words.
- Beside the spec: covered files, functions, sync commit; move it only after confirming.
- Stuck: three failed approaches on one goal: stop, report the gap.

## Bugs
- Found: fix it; failing test first (property seed or integration), then the fix.
- Write the fix per [jo](../jo/SKILL.md).
- Not from this change: fix as own commit, after the task.
- Needs a design trade-off or breaks external callers: recommend, ask; keep working.

## Order
Target, spec, tests, check (break once), report.

## Report
- Sized to the change: small change, one line.
- Tests run, results, data source; added, deleted, why; mocks, why.
- Properties, tool, bounds, states; checks seen failing; counterexamples: bug or spec error.
- Bugs: fixed, or asked and why.
- Unproved, unverified: listed, why.

## Modes
- `/verify prune`, "prune the tests": follow [prune.md](prune.md).
- Covered code changed since the sync commit, `/verify sync`: follow [sync.md](sync.md).
