UV := uv run

.PHONY: docs


docs:
	rm -rf docs/_build
	cd docs && uv run make livehtml

install:
	uv sync --all-groups

lint:
	uv run pre-commit run --all-files

build:
	uv run sphinx-build -W -b html docs docs/_build

check: lint build

.PHONY: install lint build check
