# Agent Guide

This repository is the tutorial "First Automated Chart": a Sphinx guide
(`docs/index.md`) that teaches journalists to make charts with Python and the
Datawrapper API, plus a practice notebook. Merging to `main` publishes the
guide to Amazon S3, so be careful.

## Repository Structure

- `docs/`: The tutorial, written in Markdown and built with Sphinx and the
  `sphinx-palewire-theme` theme. `docs/conf.py` is the only Python file.
- `_notebooks/`: The notebook and sample data students follow along with.
- `scripts/`: Worktree helpers and the suppression check.
- `tests/`: Tests for the helper scripts and agent skills.
- `.github/workflows/`: Documentation build and deploy, plus security checks.

## Rules for this repository

- **Do not change tutorial text, code samples, or the commands the tutorial
  teaches** unless the task asks for it. If a lint or type rule would rewrite
  teaching code, exclude the file in `pyproject.toml` (see `[tool.ruff]` and
  `[tool.ty.src]`) and say so in the pull request. `docs/index.md`, the README
  and `_notebooks/` are left out of Ruff and the style hooks for that reason.
- The `Documentation` workflow deploys to S3 on every push to `main`. Never
  dispatch it or merge to `main` without a person's approval.
- The tutorial uses a Datawrapper API token. Tests never call Datawrapper.
  Never commit `.env` files or tokens, and never put a token in a docs page.
  `.env.example` lists the variable name.

## Development Workflow

```sh
make bootstrap  # Prepare this checkout and install locked dependencies
make check      # Fast, non-mutating lint, format, type and workflow checks
make verify     # Everything CI runs: checks, tests and a strict docs build
make serve      # Preview the tutorial with live reload
```

Use `make fix` or `make format` only when changes to source files are
intended. `make hooks` may also modify files.

If your shell sets `UV_ENV_FILE=.env` but a fresh worktree has no `.env`, the
`make` targets skip it for you. Never create or copy a `.env` just to silence
the error.

## Python Standards

- Python 3.13 (pinned in `.python-version`; the lesson teaches that version).
- Ruff for lint and format, ty for types, zizmor for workflows, pytest for tests.
- Suppressing a rule needs a reason in `pyproject.toml` (per-file ignores).
  `make check` fails if suppressions grow past `scripts/suppression_baseline.json`.
- Write Google-style docstrings with inputs, outputs and examples. Use short
  type hints (`list[str]`, `X | None`).

## Safety

Never commit secrets. Ask a person before publishing, tagging, releasing or
deploying anything.
