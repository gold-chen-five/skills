# skills

Agent skills for Claude Code, Codex, OpenCode.

| Skill | Does | Call |
|---|---|---|
| [jo](skills/jo) | Coding habits: simple code, tests that catch the bug, clean commits, terse docs. Shrinks repos on request. | `/jo` |
| [verify](skills/verify) | Verification: integration and e2e tests on real data, targeted formal checks (TLA+, Lean). Prunes tests, resyncs checks on request. | `/verify` |

## Install

```bash
bunx skills add gold-chen-five/skills --skill '*'     # all
bunx skills add gold-chen-five/skills --skill jo
bunx skills add gold-chen-five/skills --skill verify
```

Pick tools: Claude Code, Codex, OpenCode.

| Tool | jo | verify |
|---|---|---|
| Claude Code | `/jo` | `/verify` |
| Codex | `$jo` | `$verify` |
| OpenCode | `/jo` | `/verify` |

- Codex: no custom slash commands, so `$`.
- Modes: `/verify prune`, `/verify sync`.
- Update: `bunx skills update`
- Remove: `bunx skills remove jo` or `verify`.
- `npx` works too.

## Add a skill

- `skills/<name>/SKILL.md`, frontmatter `name: <name>`.
- Name = folder; lowercase, digits, hyphens.
- `README.md` beside it, for humans.
- Add a table row.
- Docs: jo style.

## License

[MIT](LICENSE)
