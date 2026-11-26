# GitHub CLI on WSL

Yes - if by `gh` you mean the **GitHub CLI**, installing it is safe. `gh` itself does nothing until a command is executed. The important distinction is:

> **Installing `gh` is harmless. Giving a coding agent an authenticated `gh` with broad permissions can give that agent power over your GitHub account.**

Since you use WezTerm + WSL Ubuntu, install it **inside WSL**, not “inside WezTerm.” WezTerm is only displaying your terminal.

### Install `gh` on WSL Ubuntu

GitHub currently recommends its official APT repository rather than Ubuntu's older community package. :chatgpt-content-reference{index="0"}

```bash
(type -p wget >/dev/null || (sudo apt update && sudo apt install wget -y)) \
  && sudo mkdir -p -m 755 /etc/apt/keyrings \
  && out=$(mktemp) \
  && wget -nv -O"$out" https://cli.github.com/packages/githubcli-archive-keyring.gpg \
  && cat "$out" | sudo tee /etc/apt/keyrings/githubcli-archive-keyring.gpg >/dev/null \
  && sudo chmod go+r /etc/apt/keyrings/githubcli-archive-keyring.gpg \
  && sudo mkdir -p -m 755 /etc/apt/sources.list.d \
  && echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main" \
     | sudo tee /etc/apt/sources.list.d/github-cli.list >/dev/null \
  && sudo apt update \
  && sudo apt install gh -y
```

Check:

```bash
gh --version
```

Then normally:

```bash
gh auth login
```

GitHub's normal login flow stores credentials and gives `gh` access according to the granted scopes. GitHub documents that its standard authentication can include `repo`, `read:org`, and `gist` access. :chatgpt-content-reference{index="1"}

## What happens if your coding agent uses `gh`?

It depends entirely on the command.

These are essentially **read/download operations**:

```bash
gh repo view pytorch/pytorch

gh issue view 123 --repo pytorch/pytorch

gh pr view 456 --repo pytorch/pytorch

gh search repos "text-to-sql"

gh search issues "good first issue"

gh repo clone pytorch/pytorch
```

For example:

```bash
gh repo clone owner/repository
```

roughly means:

```text
GitHub
   ↓
download repository
   ↓
create new local directory
   ↓
checkout files
```

It **doesn't randomly modify your existing source code**.

If you're currently here:

```text
~/projects/my-project/
```

and the agent runs:

```bash
cd /tmp
gh repo clone owner/example
```

you end up with:

```text
/tmp/example/
```

Your project remains untouched.

### But `gh` is not read-only

There are commands that can modify GitHub:

```bash
gh issue create
gh issue close
gh pr create
gh pr merge
gh release create
gh repo create
gh repo delete
gh secret set
gh workflow run
gh api --method DELETE ...
```

And commands such as:

```bash
gh pr checkout 123
```

can change the branch/working tree of the **local repository**.

So think about it like this:

| Command | Local code | GitHub |
|---|---|---|
| `gh search repos` | No change | Read |
| `gh repo view` | No change | Read |
| `gh issue view` | No change | Read |
| `gh pr view` | No change | Read |
| `gh repo clone` | Creates new folder | Read |
| `gh pr checkout` | Can change checkout | Read |
| `gh issue create` | No source change | **Write** |
| `gh pr create` | No direct source change | **Write** |
| `gh pr merge` | May later affect local on pull | **Write** |
| `gh repo delete` | - | **Dangerous write** |
| `gh secret set` | - | **Sensitive write** |

GitHub's fine-grained permissions explicitly separate read operations from write operations such as modifying repositories, secrets, workflows, etc. :chatgpt-content-reference{index="2"}

## What I would do for your coding agents

Because you use agents to explore GitHub issues and other repositories, give them this rule:

```text
GitHub CLI policy:

Allowed without confirmation:
- gh search repos
- gh search issues
- gh search prs
- gh repo view
- gh issue view
- gh pr view
- gh repo clone

Clone external repositories only into /tmp or ~/oss, never inside the current project.

Require my explicit approval before:
- gh pr create
- gh pr merge
- gh issue create/edit/close
- gh release create/delete
- gh repo create/delete/edit
- gh secret *
- gh workflow run
- gh api with POST/PUT/PATCH/DELETE
- git push
- git push --force
- changing GitHub authentication or permissions

Never display, read, copy, or print authentication tokens.
```

You can put something similar into your `AGENTS.md`, `CLAUDE.md`, or coding-agent instructions.

### But instructions alone are not a security boundary

An agent could technically still execute another command if its shell has unrestricted access.

A stronger setup is:

```text
Coding Agent
     │
     ├── filesystem permissions
     │
     ├── shell approval rules
     │
     └── GH_TOKEN
            │
            ▼
      Read-only token
            │
            ├── Repository metadata: READ
            ├── Contents: READ
            └── Pull requests/issues: READ
```

For an agent that only needs to **search GitHub and inspect code**, don't give it write permissions such as:

```text
Contents: Write
Administration: Write
Actions: Write
Secrets: Write
Pull Requests: Write
Issues: Write
```

Fine-grained GitHub tokens let you constrain access to specific repositories and specific permission classes. :chatgpt-content-reference{index="3"}

## One particularly important thing

Do **not** casually allow an agent to execute:

```bash
gh auth token
```

because GitHub documents that this command outputs the authentication token. :chatgpt-content-reference{index="4"}

Also avoid letting an agent inspect:

```bash
~/.config/gh/
```

or run commands intended to dump secrets/environment variables.

### For your use case

If your goal is:

> “Agent, find a GitHub issue, inspect the repository, clone it somewhere, understand the implementation, and tell me whether I should work on it.”

Then allowing:

```bash
gh search ...
gh repo view ...
gh issue view ...
gh pr view ...
gh repo clone ...
```

is very useful and relatively low-risk.

I would **not** give the agent unrestricted permission to run every `gh` command automatically. Keep **read + clone automatic**, and require approval for **push/create/edit/merge/delete/authentication** operations. That gives you most of the benefit without giving an autonomous coding agent unnecessary control over your GitHub account.
