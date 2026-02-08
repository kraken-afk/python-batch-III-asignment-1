dev:
	uv run uvicorn main:app --reload

migration:
	uv run alembic revision --autogenerate -m "new migration"

migrate:
	uv run alembic upgrade head

db-reset:
	rm -f database.db
	uv run alembic upgrade head
