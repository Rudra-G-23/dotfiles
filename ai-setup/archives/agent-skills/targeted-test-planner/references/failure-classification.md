# Failure Classification

Use one primary classification. Base it on the earliest meaningful failure and the relationship between the failing path and the patch.

## PATCH

Use when evidence connects the failure to the changed behavior.

Strong signals:
- targeted test reaches changed code and an assertion/regression fails
- traceback points into modified code in the relevant execution path
- the same targeted command passes on baseline and fails after the patch
- compile/type error is introduced directly by the modified file
- changed API/fixture/output no longer satisfies directly related tests

Do not use merely because the repository is dirty or a test command exited nonzero.

## ENVIRONMENT

Use when the selected test cannot execute correctly because of local/runtime/tooling conditions unrelated to patch logic.

Examples:
- compiler/system library absent
- wrong Node/Python/Rust/Java version
- database/service is not running
- permission/read-only filesystem issue
- unsupported CPU/GPU/runtime
- Docker unavailable
- corrupted cache or local tool configuration
- build OOM/resource failure without evidence of code regression

If the patch modifies build configuration or resource behavior itself, reassess before calling it environment-only.

## MISSING_OPTIONAL_DEP

Use when the failure is caused by an optional test/runtime extra that is not installed and the repository treats it as optional.

Strong signals:
- import error names a package declared under optional/test extras
- test is marked/skipped conditionally when an optional package is absent
- contribution docs prescribe a specific extra only for this subsystem
- CI job installs a component-specific optional group before these tests

Do not recommend `all extras` when one documented extra/package is sufficient.

If the dependency is mandatory for the base project, classify as `ENVIRONMENT` rather than optional.

## UPSTREAM_UNRELATED

Use when the failure does not intersect the patch and evidence indicates it is pre-existing or belongs to another subsystem.

Strong signals:
- identical failure occurs on clean upstream/baseline
- failing test/file is outside the changed dependency path and targeted changed-behavior tests pass
- repository/CI already records the same known failure
- broad suite uncovers a failure requiring unrelated optional services/dependencies not used by the patch

Do not assume unrelatedness solely from a different filename; shared fixtures/global configuration can connect apparently distant tests.

## UNKNOWN

Use when evidence is insufficient or conflicting.

Typical cases:
- only a truncated final error is available
- test fails during collection and optional-vs-required dependency status is unknown
- failure is intermittent/flaky and no baseline exists
- changed code touches global configuration that may explain a distant failure

Next evidence should discriminate categories with minimum cost. Prefer, in order:
1. complete first traceback/error
2. rerun one failing test with verbose output
3. inspect dependency declaration/test marker
4. compare same narrow command on baseline
5. inspect relevant CI job

Do not solve `UNKNOWN` by immediately running the full suite.

## Mixed failures

If one command contains multiple failures, identify the earliest blocker and optionally note secondary categories. Example:

- Primary: `MISSING_OPTIONAL_DEP` — collection stops because `pyarrow` is absent.
- Secondary: cannot assess patch behavior until collection succeeds.

Do not call downstream tests `PATCH` failures if they never executed.
