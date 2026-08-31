.PHONY: run dev

run:
	uv run flask --app 2026_08_31_flask:app run

dev:
	uv run flask --app 2026_08_31_flask:app run --debug
