---
name: conventional-commits
description: Write and validate Conventional Commit messages for this research project.
---

# Conventional Commits

Follow [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/) and the project rules in `AGENTS.md`.

Use `<type>(optional-scope)!: <description>` with a concise subject. Use `feat`, `fix`, `docs`, `test`, `refactor`, `perf`, `build`, `ci`, or `chore`. Add a body after a blank line when the reason or validation needs explanation. Mark breaking changes with `!` or a `BREAKING CHANGE:` footer.

To activate local enforcement once per clone:

```bash
python3 .agents/skills/conventional-commits/scripts/check_commit_message.py --install
```

The committed `.githooks/commit-msg` hook calls this skill's script. The script checks message shape and length; the author must still ensure the description is accurate and imperative. After changing the checker, run `uv run pytest -q tests/test_commit_message.py` and `uv run ruff check .agents/skills/conventional-commits/scripts`.
