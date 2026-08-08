.PHONY: test bench

test:
	uv run pytest --cov --cov-report=term-missing tests/unit

bench:
	uv run pytest --benchmark-only
