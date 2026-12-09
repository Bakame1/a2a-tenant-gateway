.PHONY: install run demo test lint

install:
	uv sync

run:
	bash scripts/run_all.sh

demo:
	bash demo.sh

test:
	uv run pytest -q

lint:
	uv run ruff check .
	uv run black --check .
