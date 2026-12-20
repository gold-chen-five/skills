# skills

Agent skills for Claude Code, Codex, OpenCode.

| Skill | Does | Call |
|---|---|---|
| [lean](skills/lean) | Coding habits: no comments, fastest, fewest lines, verified, terse docs. Shrinks repos on request. | `/lean` |

## Install

```bash
bunx skills add gold-chen-five/skills --skill lean
# or
npx skills add gold-chen-five/skills --skill lean
```

Pick tools: Claude Code, Codex, OpenCode.

| Tool | Call |
|---|---|
| Claude Code | `/lean` |
| Codex | `$lean` (no custom slash commands) |
| OpenCode | `/lean` |

- Update: `bunx skills update`
- Remove: `bunx skills remove lean`
- `npx` works too.

## Add a skill

- `skills/<name>/SKILL.md`, frontmatter `name: <name>`.
- Name = folder; lowercase, digits, hyphens.
- `README.md` beside it, for humans.
- Add a table row.
- Docs: lean style.

## License

[MIT](LICENSE)
