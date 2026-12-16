# skills

Agent skills for **Claude Code**, **Codex** and **OpenCode**. Install only the ones you
need.

| Skill | What it does | Use |
|---|---|---|
| [geohot](skills/geohot) | Tells the agent it now writes better code than geohot, per his post [AI is Now Smarter than Me](https://geohot.github.io/blog/jekyll/update/2026/11/30/ai-is-smarter-than-me.html), and holds it to that: shorter, correct, faster and easier to maintain than a top human's code. Runs the repo on GitHub by itself (issues, PRs, review, merge). | `/geohot` |
| [lean](skills/lean) | geohot distilled into the user's coding habits, one line per rule: no comments, fastest, fewest lines, verified, conventional commits. Can also shrink an existing repo without changing behaviour. | `/lean` |

## Install

```bash
bunx skills add gold-chen-five/skills --skill geohot   # or --skill lean
# or
npx skills add gold-chen-five/skills --skill geohot
```

That's it. It asks which tools to install for; pick Claude Code, Codex and/or OpenCode.

| Tool | Switch on with |
|---|---|
| Claude Code | `/geohot` |
| Codex | `$geohot` (Codex has no custom slash commands) |
| OpenCode | `/geohot` |

Update with `bunx skills update` (or `npx skills update`), remove with
`bunx skills remove geohot` (or `npx skills remove geohot`).

## Adding a skill

Create `skills/<name>/SKILL.md` with `name: <name>` in the frontmatter. The folder name and
`name` must match, in lowercase letters, digits and hyphens. Add a `README.md` next to it
for humans, then add a row to the table above.

## License

[MIT](LICENSE)
