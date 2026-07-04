.PHONY: setup dev test seed backup

setup:
	@bash scripts/setup.sh

dev:
	@echo "Starting backend on :8000 and frontend on :5173. Ctrl+C stops both."
	@trap 'kill 0' EXIT; \
	(cd backend && ../backend/.venv/bin/uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload) & \
	(cd frontend && npm run dev) & \
	wait

test:
	@cd backend && ../backend/.venv/bin/pytest -q

seed:
	@backend/.venv/bin/python scripts/seed.py

backup:
	@bash scripts/backup.sh
