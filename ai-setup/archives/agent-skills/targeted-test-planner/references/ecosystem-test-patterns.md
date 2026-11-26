# Ecosystem Test Patterns

These are generic patterns, not repository-canonical commands. Prefer repository docs/scripts/configuration when available.

## Python / pytest

Narrowest forms:

```text
pytest path/to/test_file.py::test_name
pytest path/to/test_file.py::TestClass::test_name
pytest path/to/test_file.py
```

Useful before broad install:
- inspect `pyproject.toml` / `tox.ini` / `pytest.ini` for markers and extras
- inspect imports in the selected test and its fixture/conftest path
- use the repository's existing environment if import succeeds

Avoid by default:
- `pytest` from repository root
- installing every optional extra
- rebuilding native extensions unless selected test imports them

## JavaScript / TypeScript — Jest

Common focused forms:

```text
npm test -- path/to/file.test.ts
npx jest path/to/file.test.ts
npx jest path/to/file.test.ts -t "test name"
```

Use the package manager already chosen by the repository. In monorepos, run from the smallest relevant workspace/package.

Avoid root-wide dependency/bootstrap commands when the package already has a usable local install.

## JavaScript / TypeScript — Vitest

```text
npx vitest run path/to/file.test.ts
npx vitest run path/to/file.test.ts -t "test name"
```

Prefer repository scripts/workspace filters when defined.

## Rust / Cargo

Focused forms:

```text
cargo test test_name
cargo test -p package_name test_name
cargo test -p package_name --test integration_test_name test_name
```

Prefer package-level tests over `cargo test --workspace`.

Check whether the selected package enables expensive default features. Use repository-documented feature flags rather than inventing `--no-default-features` combinations.

## Go

Focused forms:

```text
go test ./path/to/package -run '^TestName$'
go test ./path/to/package
```

Avoid `go test ./...` until package-level behavior is proven or broader coverage is justified.

## Java / Maven

Typical focused forms:

```text
mvn -Dtest=TestClass#testMethod test
mvn -Dtest=TestClass test
```

In multi-module projects, prefer the relevant module and its documented dependency flags.

## Java / Gradle

Typical focused form:

```text
./gradlew :module:test --tests 'package.TestClass.testMethod'
```

Prefer module task over repository-wide `test`.

## CMake / CTest

When the build already exists:

```text
ctest -R 'specific_test_regex' --output-on-failure
```

Do not recommend configuring/rebuilding the entire project until you establish that the selected test binary is missing or stale.

## Bazel

Prefer the smallest test target:

```text
bazel test //path/to/package:specific_test
```

Avoid broad `//...` targets unless required.

## Large native projects

For projects such as PyTorch, TensorFlow, compiler stacks, database engines, or mixed Python/C++ repositories:

1. Determine whether the changed path is pure Python/JS/docs/config or actually requires native code.
2. Search for an existing targeted test that can run against the current build/install.
3. Check whether the repository provides prebuilt/dev binaries or a narrow build target.
4. Warn explicitly before commands that trigger full native builds.
5. Do not start a multi-hour build solely because the root test command happens to require it.

## Documentation-only changes

Use the narrowest relevant doc validation:
- changed-page build if supported
- link/checker for changed docs
- lint/format check for changed file

Do not require the software's entire runtime test suite unless the docs execute code examples affected by the change.
