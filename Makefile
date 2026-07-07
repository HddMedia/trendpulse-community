.PHONY: install test lint run once docker-up docker-down

install:
	python -m pip install -e ".[dev]"

test:
	pytest -q

lint:
	ruff check src tests

run:
	trendpulse

once:
	trendpulse --once

docker-up:
	docker compose up -d --build

docker-down:
	docker compose down
