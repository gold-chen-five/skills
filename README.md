# skills

Agent skills for Claude Code, Codex, OpenCode.

| Skill | Does | Call |
|---|---|---|
| [jo](skills/jo) | Coding habits: no comments, fastest, fewest lines, verified, terse docs. Shrinks repos on request. | `/jo` |
| [verify](skills/verify) | Verification: integration and e2e tests on real data, targeted formal checks (TLA+, Lean). Prunes tests, resyncs checks on request. | `/verify` |

## Install

```bash
bunx skills add gold-chen-five/skills --skill jo
# or
npx skills add gold-chen-five/skills --skill jo
```

Pick tools: Claude Code, Codex, OpenCode.

| Tool | Call |
|---|---|
| Claude Code | `/jo` |
| Codex | `$jo` (no custom slash commands) |
| OpenCode | `/jo` |

- Update: `bunx skills update`
- Remove: `bunx skills remove jo`
- `npx` works too.

## Add a skill

- `skills/<name>/SKILL.md`, frontmatter `name: <name>`.
- Name = folder; lowercase, digits, hyphens.
- `README.md` beside it, for humans.
- Add a table row.
- Docs: jo style.

## License

[MIT](LICENSE)
