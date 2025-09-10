.PHONY: up down migrate seed fmt test build

up:
	docker-compose up -d --build

down:
	docker-compose down

migrate:
	docker-compose run --rm backend sh -c "alembic upgrade head"

seed:
	docker-compose run --rm backend sh -c "python -m app.seeds.seed"

fmt:
	docker-compose run --rm backend sh -c "black . && isort ."

test:
	docker-compose run --rm backend sh -c "pytest -q"
