# shrink

Less code to understand: same behaviour, every feature kept, no slower.

- Start: note the commit; full tests pass. Thin tests: first add ones that pin today's behaviour.
- Cut, biggest first: dead code, duplicates, unused options and config, reinvented standard library, needless dependencies.
- Not golfed: no crammed lines, no shortened names.
- Each cut: own commit, affected tests pass.
- Each module: full tests, old and new output compared on many inputs, hot paths timed. Different or slower: revert.
- Bug found: keep the behaviour and note it; after the shrink, fix it in its own commit with a test.
- Stop when cuts get small: a few lines each.
- Report: lines cut without tests (`git diff --shortstat <start> -- . ':!*test*'`), bugs found and fixed.
