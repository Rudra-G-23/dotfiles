# dotfiles

Personal setup notes and config for a WSL2 + Ubuntu + Zsh + WezTerm + VS Code environment.

## Setup order

1. [`terminal-setup/wsl/`](terminal-setup/wsl) - install WSL2, VS Code's WSL extension, folder layout
2. [`terminal-setup/zsh/`](terminal-setup/zsh) - shell (`.zshrc`), Starship prompt, plugins
3. [`terminal-setup/wezterm/`](terminal-setup/wezterm) - terminal emulator config
4. [`vscode-setup/fonts/`](vscode-setup/fonts) - font & theme used across VS Code and the terminal
5. [`vscode-setup/`](vscode-setup) - editor settings, per-repo overrides, saved profiles
6. [`vscode-setup/git/`](vscode-setup/git) - git identity and SSH setup for GitHub
7. [`python/`](python) - pyenv-based Python setup

## Tools

- [`web/docker/`](web/docker) - Docker on WSL notes
- [`web/go/`](web/go) - Go installation notes
- [`web/postgres/`](web/postgres) - PostgreSQL on WSL notes
- [`ai-setup/ollama/`](ai-setup/ollama) - local LLMs via Ollama, incl. VS Code autocompletion setup
- [`ai-setup/claude/`](ai-setup/claude) - Claude Code settings reference
- [`terminal-setup/herdr/`](terminal-setup/herdr) - multi-agent terminal tool
- [`tools/`](tools) - standalone utility guides and helpers

## Agent resources

- [`.agents/`](.agents) - shared, model-invocable skills and agent rules
- [`.agents/prompts/`](.agents/prompts) - reusable agent prompts
- [`ai-setup/archives/agent-skills/`](ai-setup/archives/agent-skills) - preserved imported skill sources and their original archives
