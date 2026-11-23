# Ecosystem detection

Use repository declarations over personal preference. When several signals exist, determine which directory contains the files relevant to the issue before selecting commands.

## Python

Priority signals:
- `uv.lock` -> uv workflow, usually paired with `pyproject.toml`
- `poetry.lock` -> Poetry
- `pdm.lock` -> PDM
- `pixi.lock` / `pixi.toml` -> Pixi environment
- `requirements*.txt` -> pip-style requirements, unless contributor docs say otherwise
- `environment.yml` / `conda-lock.*` -> Conda/Mamba workflow

Inspect `pyproject.toml` for test extras/dependency groups and tool configuration. Do not install all extras by default.

## JavaScript / TypeScript

Prefer an explicit `packageManager` field in `package.json`, then the committed lockfile:
- `pnpm-lock.yaml` -> pnpm
- `yarn.lock` -> Yarn; inspect repo config to distinguish versions
- `bun.lock` or `bun.lockb` -> Bun
- `package-lock.json` -> npm

For workspaces/monorepos, locate the affected workspace before running a root install. Inspect `pnpm-workspace.yaml`, npm/yarn workspaces, `turbo.json`, `nx.json`, or similar orchestration files.

## Rust

- `Cargo.toml` + `Cargo.lock` -> Cargo
- inspect `[workspace]` and package membership
- prefer `cargo test -p <package> ...` over `cargo test --workspace` during initial validation

## Go

- `go.mod` -> Go modules
- `go.work` -> multi-module workspace
- target the affected module/package first

## Java / Kotlin

Prefer repository wrappers:
- `gradlew` / `gradlew.bat` -> Gradle wrapper
- `mvnw` / `mvnw.cmd` -> Maven wrapper
- `pom.xml` without wrapper -> Maven

Avoid system Gradle/Maven when a wrapper exists.

## C / C++ / native-heavy projects

Common signals: `CMakeLists.txt`, `meson.build`, `BUILD`/`BUILD.bazel`, `WORKSPACE`, `MODULE.bazel`, `conanfile.*`, `vcpkg.json`.

Do not assume a full native build is necessary. First inspect contributor docs and the issue's touched component for targeted unit tests, generated-file-only changes, docs/tests that use prebuilt artifacts, or package-specific build targets.

## Mixed repositories

A repository can legitimately contain several ecosystems. Do not choose one globally. Map the issue to the nearest manifest/lockfile and use the toolchain for that subproject. Root-level orchestration is only required when contributor docs or dependency relationships make it necessary.
