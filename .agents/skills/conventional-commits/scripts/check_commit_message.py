"""Validate a Conventional Commit message or install this repository's Git hook."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

ALLOWED_TYPES = "feat|fix|docs|test|refactor|perf|build|ci|chore"
SUBJECT = re.compile(rf"^(?:{ALLOWED_TYPES})(?:\([a-z][a-z0-9-]*\))?!?: [^\s].*$")
MAX_SUBJECT_LENGTH = 72


def validate_message(message: str) -> str | None:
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

    error = validate_message(args.message_file.read_text(encoding="utf-8"))
    if error:
        print(f"Invalid Conventional Commit: {error}", file=sys.stderr)
        print("Example: feat(notebooks): add cohort comparison", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
