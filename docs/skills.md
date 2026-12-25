# Recommended agent skills

Skills are optional agent instructions, not Python dependencies. Review a skill and its license before installing it into a new project. Prefer official vendor sources where available; record the pinned revision when adopting one. Do not copy an entire skill collection into every study.

| Source | Skills to consider | When useful |
| --- | --- | --- |
| [Marimo official](https://github.com/marimo-team/skills) | `marimo-notebook`, `jupyter-to-marimo`, `implement-paper`, `marimo-batch` | Notebook authoring, migration, and paper implementations |
| [Hugging Face official](https://github.com/huggingface/skills) | `hf-cli`, `huggingface-datasets` | Hub datasets, model assets, and metadata |
| [Cursor pstack](https://github.com/cursor/plugins/blob/main/pstack/README.md) | `benchmark-checklist`, `tdd`, `show-me-your-work`, `technical-writing`, `create-verification-skill` | Engineering and evidence checks; review harness compatibility first |
| [K-Dense scientific agent skills](https://github.com/K-Dense-AI/scientific-agent-skills) | literature review, experimental design, EDA, statistical analysis, Polars, SymPy, scientific visualization | Specialist research workflows; review source quality and citations |

Marimo documents installation via `uvx deno -A npm:skills add marimo-team/skills`. For Codex, install selected project skills under `.agents/skills/` and document their source, revision, and license. The included `.agents/skills/research-record/` skill captures this template's provenance and reporting checks. pstack's model setup skill is harness-specific and should not be auto-installed or applied to a research repository.
