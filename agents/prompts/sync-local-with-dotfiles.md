# Sync local WSL2 configuration to this dotfiles repository

Synchronize this repository with the configuration currently in use on this WSL2 machine. The repository is the durable, version-controlled source of truth after this task completes. Do not make speculative changes.

## Goal

Find configuration that is active locally but absent from this repository, then add only the missing portable configuration and documentation needed to restore it on another WSL2 machine. Keep existing repository configuration when it is newer or intentionally different.

## Required audit order

1. Read `AGENTS.md`, `.agents/README.md`, repository `README.md`, and any relevant directory README before changing files.
2. Audit the complete WSL2 environment before comparing files. Inspect the active configuration and its resolved symlink targets for:
   - agent skills, prompts, rules, and global links for Codex and Claude Code;
   - shell configuration, including Zsh, Starship, aliases, functions, completions, and plugins;
   - WSL2 configuration, shell startup files, Windows interop settings, mounts, and useful command shortcuts;
   - developer tools and terminal configuration that this repository already documents or manages;
   - all other local dotfiles that are safe, portable, and relevant to this repository's scope.
3. Inventory the repository's corresponding files. Compare content, not only filenames. Record whether each item is already synchronized, missing from the repository, local-only by design, generated, host-specific, secret-bearing, or conflicting.
4. Add or update only items that are missing or demonstrably stale in this repository. Preserve existing user changes and avoid overwriting a newer repository version with an older local copy.

## Rules

- Never copy secrets, tokens, private keys, machine IDs, caches, logs, histories, extension state, generated files, or absolute paths specific to one machine.
- Replace sensitive values with documented placeholders only when the configuration is otherwise useful.
- Preserve the shared agent library contract: `.agents/skills` is canonical, `.claude/skills` resolves to it, and each installed `~/.codex/skills/<skill>` resolves to it. Verify symlink targets before changing them.
- Keep third-party skills as relative symlinks to their verified source. Do not modify their upstream contents.
- Do not delete local configuration or repository files merely because they are absent on the other side. Report conflicts and stale candidates instead.
- Use the repository's existing directory layout and documentation style. Create a new directory only when no appropriate home exists.
- Do not make unrelated formatting changes.

## Verification and handoff

After changes:

1. Verify every added symlink resolves and every added skill contains `SKILL.md`.
2. Run the most relevant syntax or configuration validation available for each changed format.
3. Review `git diff` and confirm no sensitive or host-specific data was added.
4. Summarize: synchronized items, intentionally skipped local-only items, conflicts needing a decision, and validation performed.
