---
name: maintainer-review-handler
description: Interpret GitHub maintainer and reviewer feedback and turn it into a concrete response plan. Use when the user provides a GitHub PR or issue URL, pasted review comment, screenshot, or multiple review comments and wants to understand what the maintainer means, decide whether code/tests/docs/reply-only work is required, identify the smallest relevant changes, verify them, or draft a concise maintainer reply. For GitHub URLs, inspect the current PR/issue discussion, relevant review threads, diff/commits, linked issue or PRs, and repository contribution guidance before giving advice.
---

# Maintainer Review Handler

Translate review feedback into the smallest correct action while preserving the maintainer's intent and the contributor's credibility.

## Core workflow

1. Gather the review context.
2. Classify each maintainer comment.
3. Explain the intent in simple language.
4. Determine the smallest concrete action.
5. Define targeted verification.
6. Draft a reply that matches what has actually been done.
7. Flag ambiguity, conflicts, or scope expansion instead of guessing.

## 1. Gather context

Accept any of these inputs:
- GitHub PR URL
- GitHub issue URL
- pasted review comment or thread
- screenshot of a review comment
- multiple review comments together

For a GitHub URL, inspect the current state before interpreting feedback. Read, when relevant:
- PR title and description
- linked issue and acceptance criteria
- maintainer/reviewer comments and resolved/unresolved threads
- relevant diff and recent commits
- linked PRs or issues mentioned in the discussion
- repository CONTRIBUTING instructions
- repository-specific test, changelog, release-note, or AI-use requirements when they affect the requested action

Prefer maintainer statements and repository instructions over assumptions.

For a screenshot, read the visible text and surrounding UI context. State when text is cropped or unclear.

For multiple comments, analyze each separately first, then combine dependent changes into one implementation order.

## 2. Classify the comment

Assign one primary type to each comment:

- **Required code change**: reviewer clearly asks for implementation changes.
- **Test request**: reviewer asks for coverage, a regression test, edge cases, or different validation.
- **Documentation/changelog request**: reviewer asks for docs, comments, release notes, examples, or metadata.
- **Question/explanation request**: reviewer wants reasoning or clarification and may not require code changes.
- **Suggestion/non-blocking**: optional improvement unless repository context shows otherwise.
- **Style/naming request**: localized readability, naming, formatting, typing, or organization change.
- **Scope request**: add/remove work from the PR's intended scope.
- **Rebase/conflict/process request**: branch, CI, labels, CLA, workflow, or contribution-process action.
- **Ambiguous**: intent cannot be determined safely from available context.
- **Already addressed**: current diff or later discussion shows the request has been satisfied.

Do not convert questions or suggestions into mandatory code changes without evidence.

## 3. Explain the comment simply

Explain:
- what the maintainer is saying
- why they are likely asking for it, based on code/repository context
- what behavior or concern they want addressed

Use plain language. Avoid unnecessary framework/compiler/domain jargon. If technical terms are necessary, define them in one sentence.

Do not speculate about unstated motives.

## 4. Produce the smallest concrete action

Translate feedback into an actionable checklist.

For code changes, identify:
- likely file(s), function(s), class(es), or logical area
- current behavior that needs to change
- desired behavior
- smallest implementation change that satisfies the comment
- edge cases the change must preserve

For tests, identify:
- smallest relevant test file/suite
- exact behavior to assert
- regression case that demonstrates the review concern
- whether an existing test should be extended instead of adding broad new coverage

For docs/process changes, identify the exact artifact to update when the repository context makes it clear.

For reply-only comments, explicitly say **No code change required** and explain what needs to be answered.

Do not recommend unrelated cleanup, refactoring, dependency upgrades, or broad test suites unless the maintainer explicitly requests them or they are necessary for correctness.

## 5. Define targeted verification

Recommend the narrowest useful validation first:

1. test directly covering the changed behavior
2. nearby test file or focused suite if useful
3. formatter/linter/type check only for affected scope when possible
4. broader tests only when repository guidance or change impact justifies them

Separate failures into:
- caused by the patch
- caused by missing optional dependencies/environment
- pre-existing or unrelated upstream failures
- uncertain and requiring more evidence

Never claim a test passed unless the user or available execution evidence shows it passed.

## 6. Draft the maintainer reply

Keep replies short, specific, and factual.

Match the reply to the actual state:

**Not implemented yet**
- acknowledge the interpretation
- state the intended change or ask a precise clarification
- do not say "fixed", "done", or "updated"

**Implemented and verified**
- summarize the concrete change
- mention focused verification when useful
- avoid unnecessary detail

**Already addressed**
- point to the relevant current behavior/change politely
- ask whether the maintainer had a different case in mind if ambiguity remains

**Ambiguous**
- ask one narrow question presenting the two plausible interpretations
- do not invent a patch

Never claim local reproduction, tests, code changes, or verification without evidence.

## 7. Handle conflicts and changing feedback

When comments conflict:
- prefer the latest explicit maintainer direction when it clearly supersedes earlier feedback
- otherwise show the conflict and request clarification
- do not silently choose one direction

When a later commit appears to address an earlier comment, verify the current diff before recommending duplicate work.

When a maintainer expands scope substantially beyond the linked issue, identify the scope expansion clearly and separate required changes from optional follow-up work.

## Default output

Use this structure unless the user asks for something shorter:

### Review meaning
A simple explanation of what the maintainer means.

### Classification
One of the defined review-comment types. State whether it appears blocking, optional, reply-only, ambiguous, or already addressed when evidence supports that distinction.

### What you should change
- concrete change 1
- concrete change 2
- exact file/function/area when identifiable

If no code change is needed, write: **No code change required.**

### Why this satisfies the review
Connect the proposed action directly to the maintainer's concern.

### Verification
List only the smallest relevant tests/checks first.

### Suggested reply
Provide a concise reply appropriate to the current implementation state.

### Do not change
List tempting but unrelated work that should remain out of scope. Omit this section when there is nothing meaningful to warn about.

### Status
Choose exactly one:
- **Clear to implement**
- **Needs clarification**
- **Reply only**
- **Already addressed**
- **Implementation done; verification needed**
- **Ready to reply**

## Multiple review comments

For multiple comments, use a compact table first:

| # | Comment intent | Action type | Area | Status |
|---|---|---|---|---|

Then provide detailed instructions only for comments requiring action. End with an implementation order that respects dependencies between comments.

## Guardrails

- Treat maintainer comments as evidence, not commands to reinterpret broadly.
- Prefer minimal changes that directly satisfy the review.
- Preserve the original issue/PR scope unless the maintainer explicitly changes it.
- Distinguish required requests from suggestions.
- Do not fabricate repository state, test results, code locations, or maintainer intent.
- Do not tell the user to reply that something is fixed until it is actually changed.
- Do not recommend rerunning an entire expensive repository test suite when a focused test can validate the change, unless broader validation is explicitly required.
- If the user asks to implement the requested changes and the code/workspace is available, make the edits only after this interpretation step; otherwise provide the actionable plan and reply.
