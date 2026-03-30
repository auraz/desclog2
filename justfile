default:
    just --list

test:
    uv run pytest -v

lint:
    uv run ruff check desclog2/

format:
    uv run ruff format desclog2/

check: lint test
