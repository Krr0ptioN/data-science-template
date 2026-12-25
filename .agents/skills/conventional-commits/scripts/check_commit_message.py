"""Validate a Conventional Commit message or install this repository's Git hook."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

ALLOWED_TYPES = "feat|fix|docs|test|refactor|perf|build|ci|chore"
SUBJECT = re.compile(rf"^(?:{ALLOWED_TYPES})(?:\([a-z][a-z0-9-]*\))?!?: [^\s].*$")
SUBJECT_PARTS = re.compile(r"^(?P<type>[a-z]+)(?:\((?P<scope>[a-z][a-z0-9-]*)\))?!?: ")
MAX_SUBJECT_LENGTH = 72
TYPE_AREAS = {
    "feat": {"application", "cli", "notebooks", "data"},
    "fix": {"application", "cli", "notebooks", "tests", "data"},
    "docs": {"docs", "skills", "citation"},
    "test": {"tests"},
    "refactor": {"application", "cli", "notebooks", "skills", "tests"},
    "perf": {"application", "cli", "notebooks"},
    "build": {"dependencies", "configuration"},
    "ci": {"ci", "tests", "skills"},
    "chore": {"configuration", "metadata"},
}
SCOPE_AREAS = {
    "cli": {"cli"},
    "notebooks": {"notebooks"},
    "tests": {"tests"},
    "docs": {"docs"},
    "data": {"data"},
    "ci": {"ci"},
    "deps": {"dependencies"},
    "skills": {"skills"},
}


@dataclass(frozen=True)
class PathRule:
    area: str
    directories: tuple[str, ...] = ()
    root_files: tuple[str, ...] = ()
    suffixes: tuple[str, ...] = ()
    name_prefixes: tuple[str, ...] = ()


PATH_RULES = (
    PathRule("tests", directories=("tests",), suffixes=("_test.py",), name_prefixes=("test_",)),
    PathRule("application", directories=("src",)),
    PathRule("cli", directories=("scripts",)),
    PathRule("notebooks", directories=("notebooks",)),
    PathRule("docs", directories=("docs",), suffixes=(".md",)),
    PathRule("data", directories=("data",)),
    PathRule("ci", directories=(".github", ".githooks")),
    PathRule("skills", directories=(".agents/skills",)),
    PathRule("dependencies", root_files=("pyproject.toml", "uv.lock")),
    PathRule("citation", root_files=("CITATION.cff", "LICENSE")),
    PathRule("configuration", suffixes=(".toml", ".yaml", ".yml"), name_prefixes=(".",)),
    PathRule("docs", root_files=("README.md", "CONTRIBUTING.md", "CHANGELOG.md")),
)


def classify_path(path: str) -> str:
    normalized = path.replace("\\", "/").strip("/")
    name = normalized.rsplit("/", maxsplit=1)[-1]
    for rule in PATH_RULES:
        under_directory = any(
            normalized == directory or normalized.startswith(f"{directory}/")
            for directory in rule.directories
        )
        matches_root_file = "/" not in normalized and name in rule.root_files
        matches_name = name.startswith(rule.name_prefixes) if rule.name_prefixes else False
        matches_suffix = name.endswith(rule.suffixes) if rule.suffixes else False
        if under_directory or matches_root_file or matches_name or matches_suffix:
            return rule.area
    return "metadata"


def changed_paths() -> list[str]:
    result = subprocess.run(
        ["git", "diff", "--cached", "--name-only"],
        check=True,
        capture_output=True,
        text=True,
    )
    return [path for path in result.stdout.splitlines() if path]


def validate_message(message: str, paths: list[str] | None = None) -> str | None:
    lines = [line.rstrip() for line in message.splitlines() if not line.startswith("#")]
    if not lines or not lines[0]:
        return "Commit message needs a subject."
    subject = lines[0]
    if len(subject) > MAX_SUBJECT_LENGTH:
        return f"Subject is {len(subject)} characters; limit is {MAX_SUBJECT_LENGTH}."
    if not SUBJECT.fullmatch(subject):
        return "Use <type>(optional-scope)!: <description> with an allowed type."
    if len(lines) > 1 and lines[1]:
        return "Leave a blank line between the subject and body."
    if paths:
        match = SUBJECT_PARTS.match(subject)
        assert match is not None
        commit_type = match.group("type")
        scope = match.group("scope")
        categorized = {path: classify_path(path) for path in paths}
        unmatched = [
            path for path, area in categorized.items() if area not in TYPE_AREAS[commit_type]
        ]
        if unmatched:
            return f"Type '{commit_type}' does not fit changed paths: " + ", ".join(unmatched[:5])
        if scope and scope in SCOPE_AREAS:
            out_of_scope = [
                path for path, area in categorized.items() if area not in SCOPE_AREAS[scope]
            ]
            if out_of_scope:
                return f"Scope '{scope}' does not cover changed paths: " + ", ".join(
                    out_of_scope[:5]
                )
    return None


def install_hook() -> None:
    repository = Path(__file__).resolve().parents[4]
    hook = repository / ".githooks" / "commit-msg"
    if not hook.is_file():
        raise SystemExit("Missing .githooks/commit-msg")
    subprocess.run(
        ["git", "config", "--local", "core.hooksPath", ".githooks"],
        cwd=repository,
        check=True,
    )
    print("Installed local commit-msg hook from .githooks/")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("message_file", nargs="?", type=Path)
    parser.add_argument("--install", action="store_true", help="Enable the local Git hook")
    args = parser.parse_args()

    if args.install:
        install_hook()
        return 0
    if args.message_file is None:
        parser.error("Pass a commit message file or --install")

    message = args.message_file.read_text(encoding="utf-8")
    error = validate_message(message, changed_paths())
    if error:
        print(f"Invalid Conventional Commit: {error}", file=sys.stderr)
        print("Example: feat(notebooks): add cohort comparison", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
