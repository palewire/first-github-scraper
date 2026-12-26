# AGENTS.md

First GitHub Scraper is a Sphinx tutorial (Markdown, MyST) that teaches free, automated web scraping with GitHub Actions. Published at palewi.re/docs/first-github-scraper/.

## Important rule

The lessons in `docs/` are the product. Do not change lesson text, screenshots or code samples without asking Ben first. Fixes to tooling, config and CI are fine.

## Setup and checks

- `make install` installs the Python dependencies with uv.
- `make lint` runs pre-commit (ruff, codespell, actionlint and more) on every file.
- `make build` builds the Sphinx docs into `docs/_build/`.
- `make check` runs lint and build. Run it before you push.
- `make docs` or `make serve` starts a live-reloading preview server.
- The docs build already prints a few warnings from lesson cross-references, so `make build` does not fail on warnings. Ask Ben before fixing them, since they sit in lesson text.

## Deploys

Merging to `main` deploys the docs to Amazon S3 through the docs workflow. Do not change how deploys work without asking Ben.

## Notes

- Dependencies are managed with uv. Edit `pyproject.toml`, then run `uv lock`.
- Do not read or commit `.env` files.
