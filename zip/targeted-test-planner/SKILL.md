---
name: targeted-test-planner
description: Plan the smallest relevant test strategy for open-source code changes and classify test failures without defaulting to full-suite installs or builds. Use when given a GitHub issue or PR URL, local repository context, git diff, changed files, test/CI logs, or a proposed patch and the user wants to know exactly which tests to run, which dependencies are actually required, whether a full suite is necessary, or whether a failure comes from the patch, environment, missing optional dependencies, unrelated upstream failures, or remains unknown.
---

# Targeted Test Planner

## Goal

Choose the narrowest test that can meaningfully validate the changed behavior. Expand testing only when the evidence requires it. Avoid broad dependency installation, full builds, and repository-wide test suites unless they are necessary to establish confidence.

## Core rules

1. Never begin with the full test suite unless the repository explicitly makes it the only practical validation path.
2. Start from the behavior changed, not from the repository root.
3. Prefer an existing single test, test function, test class, or directly related test file before a package/module suite.
4. Expand one level at a time: single test -> related test file -> related module/package -> broader integration/CI target -> full suite only if justified.
5. Do not recommend installing optional/heavy dependencies until a selected test actually requires them.
6. Distinguish collection/import/setup failures from assertion/behavior failures.
7. Do not blame the patch without evidence that the failing path intersects the changed behavior.
8. Treat unrelated pre-existing failures as separate from patch validation.
9. Prefer repository-provided commands and contribution guidance over invented commands.
10. For resource-heavy projects, explicitly identify when a command will trigger a native build, compiler toolchain, Docker service, model download, browser install, database, GPU stack, or large dependency sync before recommending it.

## Accepted inputs

Work with any combination of:

- GitHub issue or PR URL
- issue/PR number plus repository
- pasted issue or maintainer discussion
- `git diff`, `git diff --cached`, or patch
- changed-file list or `git status`
- local repository path/tree
- `pyproject.toml`, `package.json`, `Cargo.toml`, `go.mod`, build/test config, or CI config
- pytest/Jest/Vitest/Cargo/Go/Maven/Gradle/CMake/Bazel/etc. output
- local or CI failure logs
- proposed fix before code is written

Do not require every input. Work from the strongest available evidence and mark unknowns explicitly.

## Workflow

### 1. Establish the changed behavior

Identify:

- exact files/functions/components changed or expected to change
- user-visible or internal behavior affected
- likely regression boundary
- direct callers/callees only when relevant
- existing tests that exercise that behavior

If given a diff, inspect changed symbols and nearby tests before searching broadly.

If given a GitHub issue/PR URL and live repository access is available, inspect the current issue/PR discussion first, then only the repository files needed to understand testing. Check, in this order when relevant:

1. issue/PR description and maintainer guidance
2. linked PRs/issues
3. changed or proposed source files
4. nearest test files
5. `CONTRIBUTING.md` / developer test docs
6. package-level test config
7. CI workflow only to learn the repository's canonical command or required environment

Do not scan the whole repository when a smaller inspection is enough.

### 2. Find the smallest meaningful test

Build a test ladder. Select the first rung that directly exercises the changed behavior.

**Rung A — single existing test**
- one pytest node id
- one Jest/Vitest test name
- one Rust test function
- one Go test name
- one Java test method/class

**Rung B — directly related test file/module**
- one test file
- one test class/module/package

**Rung C — focused subsystem suite**
- package/component tests that cover interactions touched by the patch

**Rung D — targeted integration/CI job**
- only when the change crosses subsystem boundaries or relies on generated/native/runtime integration

**Rung E — full suite/build**
- only when repository policy requires it, no narrower command exists, or the change has genuinely broad impact

Always explain why the chosen rung is sufficient for the current step.

### 3. Inspect dependency cost before recommending a command

For each proposed command, identify whether it needs:

- already-installed project runtime only
- test extra/dev extra
- optional package extra
- system library/compiler
- native extension build
- Docker/service/database
- browser/runtime download
- GPU/CUDA/ROCm stack
- network/API credentials
- large artifact/model/data download

Prefer a narrower command or environment if it avoids unrelated setup.

If a command such as `uv sync --all-extras`, root-level `pip install -e .`, monorepo-wide `npm install`, full PyTorch build, `cargo test --workspace`, or equivalent would install/build much more than the selected test requires, do not recommend it by default.

### 4. Produce a staged test plan

Return no more than three stages unless the repository genuinely needs more:

1. **Run now** — smallest relevant command
2. **Run next if it passes** — one broader confidence check
3. **Only if required before PR** — repository-mandated or integration-level validation

For every stage, include:

- exact command when supported by evidence
- what it validates
- expected cost: low / medium / high
- prerequisites actually required
- stop condition

If the exact command cannot be verified, label it `candidate command` rather than presenting it as repository-canonical.

### 5. Classify failures from evidence

Use exactly one primary category from `references/failure-classification.md`:

- `PATCH`
- `ENVIRONMENT`
- `MISSING_OPTIONAL_DEP`
- `UPSTREAM_UNRELATED`
- `UNKNOWN`

Read `references/failure-classification.md` whenever classifying a real failure log.

Do not classify from the final error line alone. Locate the earliest meaningful failure and determine which phase failed:

1. dependency resolution/install
2. build/compile
3. test discovery/collection/import
4. fixture/setup/service startup
5. execution/assertion
6. teardown

A failed test command does not imply a failed patch.

### 6. Decide whether to continue, fix setup, or stop

Use these rules:

- `PATCH` -> debug the changed behavior; rerun the same narrow test after the fix.
- `ENVIRONMENT` -> repair only the environment required for the selected test, then rerun it.
- `MISSING_OPTIONAL_DEP` -> install the smallest documented optional dependency/extra only if the selected test genuinely requires it; otherwise select a different relevant test.
- `UPSTREAM_UNRELATED` -> record the failure and continue targeted validation; do not modify unrelated code just to make the suite green.
- `UNKNOWN` -> gather one additional discriminating piece of evidence, preferably a narrower command or known-good baseline, rather than escalating immediately to the full suite.

Stop expanding when the changed behavior is covered, its directly related tests pass, and no repository rule requires broader local validation.

## Baseline comparison

When attribution is uncertain and practical, compare the same failing command against an unmodified baseline (upstream branch, clean worktree, or pre-patch commit).

Interpretation:

- fails before and after patch in the same way -> strong evidence for `UPSTREAM_UNRELATED` or `ENVIRONMENT`
- passes before patch, fails after patch, and failure intersects changed behavior -> strong evidence for `PATCH`
- cannot run before or after because setup/import/build fails -> classify setup cause first, not patch behavior

Do not require a baseline run when it would trigger an expensive build or large install disproportionate to the issue.

## Ecosystem commands

Read `references/ecosystem-test-patterns.md` when converting a test target into a command. Prefer commands already documented by the repository over generic examples in that reference.

## Output format

Use this structure by default:

### Test target
**Changed behavior:** [one sentence]
**Smallest relevant test:** [test/function/file]
**Why this is enough first:** [short reason]

### Run now
```text
[exact command, or "candidate command" if not verified]
```
- Validates: ...
- Cost: Low / Medium / High
- Needs: ...
- Avoid for now: ...

### If it passes
[one next-level command or state that no broader local test is necessary]

### Failure assessment
**Classification:** `PATCH | ENVIRONMENT | MISSING_OPTIONAL_DEP | UPSTREAM_UNRELATED | UNKNOWN`
**Evidence:** [specific log/test evidence]
**Next action:** [single concrete next step]

### Full suite?
**Needed now:** Yes / No / Only before PR
**Reason:** [one sentence]

When no test has been run yet, replace `Failure assessment` with:

### If it fails, check in this order
1. collection/import/setup failure
2. missing optional dependency
3. environment/toolchain/service problem
4. assertion in changed behavior
5. same failure on baseline

## Quality bar

Before finalizing, verify:

- the first command is the smallest test that actually exercises the change
- the command does not accidentally trigger a repository-wide build/install without warning
- the plan separates test validation from environment validation
- every failure classification cites concrete evidence
- optional dependencies are not treated as mandatory without proof
- unrelated failures are not turned into unrelated code changes
- the user receives a clear stop/continue decision
- the full suite is not recommended merely as a generic best practice
