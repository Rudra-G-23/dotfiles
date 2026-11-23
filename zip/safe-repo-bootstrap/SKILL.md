---
name: safe-repo-bootstrap
description: Safely bootstrap an open-source GitHub repository for contribution with minimal local setup. Use when the user provides a repository or issue URL and wants to fork, clone, create a branch or worktree, inspect CONTRIBUTING/AGENTS/AI policies, detect the package manager or build system, or prepare a lightweight development workspace without downloading or building unrelated dependencies. Prefer existing clones and worktrees, avoid destructive Git commands, and defer dependency installation until the issue scope is known.
---

# Safe Repo Bootstrap

Prepare a contribution workspace without disturbing existing work or triggering a heavyweight setup. Inspect first; install later.

## Core rules

- Treat the repository and issue URL as the source of truth for repo identity.
- Never run destructive commands such as `git reset --hard`, `git clean -fdx`, forced checkout, or branch deletion unless the user explicitly requests and understands them.
- Never overwrite local changes. If the existing checkout is dirty or already used for another task, create a new worktree.
- Do not recursively initialize submodules by default.
- Do not install all dependencies, build the whole project, or run the full test suite during bootstrap.
- Do not assume the root package is the affected package in a monorepo.
- Read contributor instructions before choosing setup commands.
- Prefer commands that are easy to undo and explain what each command changes.
- If a command would create a remote fork, push a branch, install packages, or make another external change, do it only when the user asked for that action; otherwise provide the exact command as the next step.

## Workflow

### 1. Resolve the repository and task

Accept any of these as input:
- GitHub repository URL
- GitHub issue/PR URL
- existing local repository path
- repository plus issue number and desired branch name

For an issue/PR URL, derive the repository from the URL. Create a short branch slug from the issue number and task, for example `fix/25938-router-loading-gate`.

### 2. Inspect before changing anything

If a local path is available, run:

```bash
python scripts/inspect_repo.py <repo-path>
```

Otherwise inspect the remote repository files before suggesting setup.

Check, in this order:
1. `CONTRIBUTING.md`, `.github/CONTRIBUTING.md`, `DEVELOPING.md`, `HACKING.md`
2. `AGENTS.md`, `.agents/`, repository-specific AI/tool-use policies
3. root `README*`
4. package/build manifests and lockfiles
5. issue-specific files or package directory once the affected area is known

Summarize only the contributor rules that affect the current task: branch/fork rules, required environment, test command, formatting/lint, changelog/news fragments, DCO/CLA, and AI disclosure.

### 3. Reuse an existing clone when safe

Determine whether an existing clone already points to the target repository.

- If clean and unused for another task: reuse it.
- If dirty, on an unrelated branch, or already hosting another contribution: leave it untouched and create a worktree from the repository's current upstream default branch.
- If no clone exists: create a lightweight partial clone with no submodule recursion.

Prefer a partial clone rather than a shallow clone because contribution workflows may need history and merge-base information:

```bash
git clone --filter=blob:none --no-recurse-submodules <fork-or-repo-url> <dir>
```

Do not add `--depth 1` unless the user specifically needs an ephemeral read-only checkout.

### 4. Set remotes safely

For fork-based contribution, aim for:
- `origin` = user's fork
- `upstream` = canonical project repository

Before adding/changing remotes, inspect `git remote -v`. Never replace an existing remote blindly.

If the user has not forked yet and GitHub CLI is available, a safe pattern is:

```bash
gh repo fork OWNER/REPO --clone=false
git clone --filter=blob:none --no-recurse-submodules https://github.com/USER/REPO.git
git -C REPO remote add upstream https://github.com/OWNER/REPO.git
```

If direct branches are expected instead of forks, preserve the repository's documented workflow.

### 5. Start from the canonical default branch

Detect the default branch; do not assume `main` or `master`.

For an existing clone:

```bash
git fetch upstream <default-branch>
git worktree add ../<repo>-<issue-or-slug> -b <branch> upstream/<default-branch>
```

If there is no `upstream`, use the canonical remote that actually tracks the project.

For a fresh clean clone, create the task branch from the canonical default branch without touching unrelated branches.

### 6. Detect the smallest relevant ecosystem

Use lockfiles/manifests before choosing commands. See `references/ecosystem-detection.md` when detection is ambiguous or the repository is a monorepo.

Rules:
- honor the committed lockfile/package-manager declaration;
- prefer repo-provided wrappers (`./gradlew`, `./mvnw`, etc.);
- identify the affected package/subproject before installing anything at the root;
- inspect scripts/tasks to find targeted test and lint commands;
- do not invent a package manager merely because a manifest exists.

### 7. Defer setup until scope is known

Before any dependency install or build, answer:
1. Which files/package are likely affected by the issue?
2. What is the narrowest test that exercises them?
3. What dependencies are required for that test only?
4. Does the repo offer a targeted extra/group/profile instead of the full dev environment?

Examples of preferred narrow setup:
- Python: install the package plus the documented test extra/group, not every optional extra.
- Node: install only in the affected workspace/package when the monorepo tooling supports it.
- Rust: use package-specific `cargo test -p <pkg> <test>` before workspace-wide tests.
- C/C++/PyTorch-scale repos: avoid full native builds until the issue truly requires them; first check whether a focused script, existing build, prebuilt package, or source-level test is sufficient.

### 8. Produce a bootstrap report

Return this compact structure:

```text
Repository: <owner/repo>
Task: <issue/PR or short description>
Workspace: <fresh clone | reused clone | new worktree>
Branch: <branch>
Base: <remote/default-branch>
Contributor rules: <important rules only>
Detected ecosystem: <package manager/build tool>
Heavy setup avoided: <what was intentionally not run>
Minimal next setup: <exact command, or "none yet">
Targeted validation: <narrowest likely command>
Ready to code: <yes/no + blocker if any>
```

When commands were actually executed, distinguish observed results from proposed next commands.

## Safety decisions

- Dirty repo + new task -> worktree, never checkout over changes.
- Existing task worktree -> create another worktree rather than repurposing it.
- Multiple lockfiles -> identify the affected subproject before selecting a package manager.
- `.gitmodules` present -> leave submodules uninitialized unless the target code needs one.
- Very large repo -> use partial clone and targeted fetch; do not fetch tags/history unnecessarily.
- Full build requested by docs but issue appears localized -> report the documented requirement, then look for a maintainer-documented focused alternative before starting the full build.
- Unknown setup -> stop at inspection and state what remains unknown; do not guess by installing tools.

## Resource

Use `scripts/inspect_repo.py` for a read-only local repository scan. It reports Git status/remotes, contributor files, manifests/lockfiles, submodules, and likely ecosystem without installing or modifying anything.

Use `references/ecosystem-detection.md` only when package-manager/build-system selection or monorepo scope is unclear.
