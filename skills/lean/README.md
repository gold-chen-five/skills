# lean

The user's coding habits, one line per rule.

- No comments, except to warn of a trap.
- Correct first, then fastest, then fewest lines.
- Once code works, rewrite it in half the lines, and again, until a cut fails or makes it
  slower.
- Edge cases right the first time, verified by running the tests, and an honest report.
- Language-standard layout and imports; a package is a library, not a folder for sorting
  code.
- Conventional commits: `feat: ...`, `fix: ...`.
- Docs structured and terse: fewest words, one fact per line.

**Shrink.** Ask it to shrink a repo or a module and it cuts as many source lines as it
can without changing behaviour or dropping a feature. Each cut is diffed against the old
code on random inputs and gets its own commit. Each module must pass the full tests and
be no slower. Files, folders and imports off the language standard are migrated to it in
their own commit, and so are docs off this style. Bugs it finds are left in place and listed in the report.

It loads by itself whenever the agent writes, changes, reviews or commits code. Use
`/lean` to call it by name.
