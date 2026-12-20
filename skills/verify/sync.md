# sync

Bring formal checks back in line after code changed without them.

## Scope
- Verification: specs, harnesses, properties, coverage records.
- Bugs found: fixed after, per SKILL.md Bugs.

## Steps
- Run each check as is; record.
- Read every commit to covered code since the sync commit.
- Renamed, moved, split code: still covered.
- New code touching guarded state: flag.
- Each change is one of:
  - No effect: judged against the spec, not the commit message.
  - Shape changed: update the spec.
  - Promise changed on purpose: update the property; cite evidence, old and new wording.
  - No evidence: bug candidate.
- Update from the code, not the result.
- Bounds: keep; reduced: say so.
- Pass: break the new code once; must fail.
- Fail: replay on real code; impossible step: fix spec; all steps happen: bug; name the commit, fix it.
- Move the sync commit only after confirming; blocked: it stays.
- Verification updates: own commit, apart from product fixes.

## Report
Per check: in sync, updated, bug or blocked; commits read; changes and why; breaks used; bugs fixed; gaps.
