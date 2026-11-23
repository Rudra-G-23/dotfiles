#!/usr/bin/env python3
"""Read-only repository bootstrap inspection. Installs nothing and changes nothing."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

CONTRIB_CANDIDATES = [
    "CONTRIBUTING.md",
    ".github/CONTRIBUTING.md",
    "DEVELOPING.md",
    "HACKING.md",
    "AGENTS.md",
    "README.md",
    "README.rst",
]

SIGNALS = {
    "Python/uv": ["uv.lock"],
    "Python/Poetry": ["poetry.lock"],
    "Python/PDM": ["pdm.lock"],
    "Python/Pixi": ["pixi.lock", "pixi.toml"],
    "Python": ["pyproject.toml", "requirements.txt", "setup.py", "setup.cfg"],
    "Node/pnpm": ["pnpm-lock.yaml"],
    "Node/Yarn": ["yarn.lock"],
    "Node/Bun": ["bun.lock", "bun.lockb"],
    "Node/npm": ["package-lock.json"],
    "Node": ["package.json"],
    "Rust/Cargo": ["Cargo.toml", "Cargo.lock"],
    "Go": ["go.mod", "go.work"],
    "Gradle": ["gradlew", "build.gradle", "build.gradle.kts", "settings.gradle", "settings.gradle.kts"],
    "Maven": ["mvnw", "pom.xml"],
    "CMake": ["CMakeLists.txt"],
    "Meson": ["meson.build"],
    "Bazel": ["MODULE.bazel", "WORKSPACE", "WORKSPACE.bazel", "BUILD", "BUILD.bazel"],
}


def run_git(root: Path, *args: str) -> str | None:
    try:
        proc = subprocess.run(
            ["git", "-C", str(root), *args],
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            check=False,
        )
    except FileNotFoundError:
        return None
    if proc.returncode != 0:
        return None
    return proc.stdout.strip()


def existing(root: Path, names: list[str]) -> list[str]:
    return [name for name in names if (root / name).exists()]


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").expanduser().resolve()
    if not root.exists():
        print(f"error: path does not exist: {root}", file=sys.stderr)
        return 2

    inside = run_git(root, "rev-parse", "--is-inside-work-tree") == "true"
    report: dict[str, object] = {
        "path": str(root),
        "is_git_repo": inside,
        "contributor_files": existing(root, CONTRIB_CANDIDATES),
        "has_agents_directory": (root / ".agents").is_dir(),
        "has_submodules": (root / ".gitmodules").is_file(),
        "ecosystem_signals": {},
    }

    if inside:
        status = run_git(root, "status", "--short") or ""
        branch = run_git(root, "branch", "--show-current") or "(detached)"
        remotes = run_git(root, "remote", "-v") or ""
        origin_head = run_git(root, "symbolic-ref", "--short", "refs/remotes/origin/HEAD")
        report.update(
            {
                "branch": branch,
                "dirty": bool(status.strip()),
                "status_short": status.splitlines(),
                "remotes": remotes.splitlines(),
                "origin_default_branch": origin_head,
            }
        )

    signals: dict[str, list[str]] = {}
    for ecosystem, names in SIGNALS.items():
        found = existing(root, names)
        if found:
            signals[ecosystem] = found
    report["ecosystem_signals"] = signals

    # Shallow two-level scan catches common monorepo package roots without traversing huge trees.
    nested: list[str] = []
    key_files = {name for names in SIGNALS.values() for name in names}
    ignored = {".git", "node_modules", ".venv", "venv", "dist", "build", "target"}
    try:
        for first in root.iterdir():
            if not first.is_dir() or first.name in ignored or first.name.startswith("."):
                continue
            for name in key_files:
                if (first / name).exists():
                    nested.append(str((first / name).relative_to(root)))
            for second in first.iterdir():
                if not second.is_dir() or second.name in ignored or second.name.startswith("."):
                    continue
                for name in key_files:
                    if (second / name).exists():
                        nested.append(str((second / name).relative_to(root)))
    except PermissionError:
        pass

    report["nested_manifests_sample"] = sorted(set(nested))[:100]
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
