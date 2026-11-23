---
name: issue-simple-learner
description: Explain software issues, bug reports, maintainer reviews, and proposed fixes in simple language before implementation. Use when the user provides a GitHub issue URL, an issue number with repository context, pasted issue/review text, or asks to understand a problem, its cause, relevant code, proposed approach, and how a fix works. Inspect live GitHub context when useful, connect the report to concrete files/functions when evidence is available, and teach only the concepts needed for that issue.
---

# Issue Simple Learner

Teach the issue before coding it.

Keep explanations concrete, beginner-friendly, and tied to repository evidence. Prefer short sentences and small examples over jargon. Define unavoidable technical terms immediately.

## Workflow

1. Identify the input form.
   - GitHub issue or PR URL: inspect the live page and relevant repository context.
   - Issue number only: resolve it from repository context already present in the conversation. If the repository cannot be determined, state that the repository name/link is needed rather than guessing.
   - Pasted issue, review, error, or code: analyze the supplied material directly.
   - Maintainer review text: explain what the reviewer is asking, why it matters, and how it changes the implementation plan.

2. Gather only the context needed to understand the issue.
   For live GitHub material, inspect as useful:
   - issue/PR description;
   - maintainer and reviewer comments;
   - linked issues or PRs that materially affect the requested change;
   - repository files, functions, tests, and configuration involved in the behavior.

   Do not perform broad repository research when a few files answer the question.

3. Separate evidence from inference.
   - Label a cause as confirmed only when code, tests, logs, or maintainer comments support it.
   - If the cause is not yet proven, say `Likely cause` and explain what evidence is missing.
   - Never invent filenames, functions, execution paths, or maintainer intent.

4. Build a mental model before proposing code changes.
   Explain:
   - what the user/system does;
   - what currently happens;
   - what should happen instead;
   - where the behavior enters the code;
   - the smallest relevant code path;
   - where the behavior diverges from the expected result.

5. Explain the proposed approach, not a full implementation, unless the user explicitly asks for code.
   Describe which part should change, why that location is appropriate, and what behavior should remain unchanged.

6. Explain the fix mechanically.
   Use this pattern when possible:
   `input -> current code path -> incorrect behavior -> change -> corrected behavior`.

7. Teach only prerequisite concepts that are necessary for this specific issue. Avoid generic tutorials.

## Default output

Adapt sections when information is unavailable, but preserve this learning order.

### 1. Problem
Explain in 2-5 simple sentences what is broken.

### 2. Expected behavior
State what should happen instead.

### 3. Cause
Explain why the current behavior occurs. Name the exact condition, assumption, branch, state, or data transformation responsible when known.

If not proven, title this section `Likely cause`.

### 4. Relevant code
Use a compact table when repository code is available:

| File / function | Why it matters |
| --- | --- |
| `path/file.ext` / `function_name` | One simple sentence |

Mention only files that matter to understanding or fixing the issue.

### 5. Current flow
Explain the smallest useful execution/data flow as numbered steps or arrows.

Example:
`request -> router -> validation -> wrong fallback -> visible bug`

### 6. Proposed approach
Explain the intended change in plain language. Cover:
- what to change;
- where to change it;
- why this is the right layer;
- what not to change.

If maintainers have proposed a direction, clearly attribute it to them rather than presenting it as independently confirmed.

### 7. How the fix works
Show a tiny before/after example.

Prefer concrete values:
- Before: input `10`, chunk size `4` -> code assumes three full chunks -> wrong result.
- After: use actual output section sizes `[4, 4, 2]` -> correct result.

Use an analogy only if it makes the mechanism easier to understand. Never substitute an analogy for the real code explanation.

### 8. What you need to understand
List at most 3-5 concepts needed for this issue, each with a one-line explanation.

### 9. Implementation map
When useful, finish with:
- likely file(s) to edit;
- test(s) to add or update;
- behavior that must remain unchanged;
- any open question that should be verified before coding.

Do not write the implementation unless requested.

## Review-comment mode

When the user says text is a review or maintainer feedback, add a short section near the top:

### What the reviewer is asking
Translate every actionable review point into plain language.

For each important point, explain:
`review comment -> underlying concern -> required code/test change`.

Distinguish blocking requests from optional suggestions only when the review wording or repository process makes that clear.

## Explanation rules

- Optimize for understanding, not sophistication.
- Prefer actual names from the codebase over abstract descriptions.
- Quote code only in small fragments when necessary; otherwise paraphrase it.
- Explain tests as evidence of behavior, not merely commands to run.
- If multiple plausible fixes exist, explain the alternatives and tradeoffs without pretending one is maintainer-approved unless evidence says so.
- Do not assess whether the issue is worth taking, merge probability, contributor competition, or laptop feasibility unless the user asks; those belong to issue-opportunity analysis.
- Do not start editing files, generating patches, or giving a full solution merely because the fix seems obvious.
- If the user explicitly asks to proceed from learning to implementation, preserve the mental model established here and then help with the implementation.

## Depth control

Default to a concise but complete explanation.

If the user says `simple`, `ELI5`, or appears confused, reduce jargon and add one tiny example.
If the user asks `deep`, expand the code path, state transitions, edge cases, and relevant tests.
