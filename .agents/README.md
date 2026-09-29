## Codex CLI

This repository uses `.agents/skills/` as the single source of truth for shared
Codex and Claude Code skills. Claude Code reads it through `.claude/skills`,
which is a symlink to `../.agents/skills`.

The global setup is connected to this repository as follows:

```text
~/.agents/skills
    -> /home/rudra/test/dotfiles/.agents/skills

~/.codex/skills/<skill>
    -> /home/rudra/test/dotfiles/.agents/skills/<skill>

~/.claude/skills
    -> ~/.agents/skills
```

Both agents therefore use the same physical skill files. Do not maintain
separate copies under `~/.codex/skills` or `~/.claude/skills`.

The root-level links were repaired after the old `codex/skills` target was
removed. Broken links to unavailable upstream skills were removed from
`~/.codex/skills`; only skills that resolve to a directory containing
`SKILL.md` are kept there.

Currently maintained shared skills:

- `change-report` - reports non-trivial code changes automatically
- `grill-me` - structured rounds for stress-testing plans and decisions
- `quick-ans` - concise answers with a brief explanation
- `shared-skill-library` - maintains the Codex and Claude Code skill links

All shared skills are available for automatic agent invocation. Keep
`disable-model-invocation` out of shared skill frontmatter unless a skill is
deliberately being made user-only.

If this repository moves, repair the three global links above. Verify them with:

```bash
for skill in ~/.codex/skills/*; do
  test -f "$skill/SKILL.md" || echo "broken: $skill"
done
test -f ~/.claude/skills/change-report/SKILL.md
```

Command execution rules use `.agents/rules/default.rules` as the single source of
truth, symlinked as `~/.codex/rules/default.rules`. `claude/settings.json` is
the template for Claude Code `permissions.deny`; keep its deny list covering the
same git/gh operations. Risky Git operations, including `git pull`,
are forbidden for Codex.
