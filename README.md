# skills

Agent skills for **Claude Code**, **Codex** and **OpenCode**. Install only the ones you
need.

| Skill | What it does | Use |
|---|---|---|

## Install

```bash
bunx skills add gold-chen-five/skills --skill <name>
# or
npx skills add gold-chen-five/skills --skill <name>
```

That's it. It asks which tools to install for; pick Claude Code, Codex and/or OpenCode.

Update with `bunx skills update` (or `npx skills update`), remove with
`bunx skills remove <name>` (or `npx skills remove <name>`).

## Adding a skill

Create `skills/<name>/SKILL.md` with `name: <name>` in the frontmatter. The folder name and
`name` must match, in lowercase letters, digits and hyphens. Add a `README.md` next to it
for humans, then add a row to the table above.

## License

[MIT](LICENSE)
