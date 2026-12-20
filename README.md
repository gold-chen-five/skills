# skills

Agent skills for **Claude Code**, **Codex** and **OpenCode**. Install only the ones you
need.

| Skill | What it does | Use |
|---|---|---|
| [lean](skills/lean) | The user's coding habits, one line per rule: no comments, fastest, fewest lines, verified, conventional commits. Can also shrink an existing repo without changing behaviour. | `/lean` |

## Install

```bash
bunx skills add gold-chen-five/skills --skill lean
# or
npx skills add gold-chen-five/skills --skill lean
```

That's it. It asks which tools to install for; pick Claude Code, Codex and/or OpenCode.

| Tool | Switch on with |
|---|---|
| Claude Code | `/lean` |
| Codex | `$lean` (Codex has no custom slash commands) |
| OpenCode | `/lean` |

Update with `bunx skills update` (or `npx skills update`), remove with
`bunx skills remove lean` (or `npx skills remove lean`).

## Adding a skill

Create `skills/<name>/SKILL.md` with `name: <name>` in the frontmatter. The folder name and
`name` must match, in lowercase letters, digits and hyphens. Add a `README.md` next to it
for humans, then add a row to the table above.

## License

[MIT](LICENSE)
