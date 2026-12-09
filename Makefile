.PHONY: check lint format typecheck test fix

check: lint typecheck test

lint:
	uv run ruff check src test
	uv run ruff format --check src test

typecheck:
	uv run pyright

test:
	uv run pytest

fix:
	uv run ruff check --fix src test
	uv run ruff format src test
