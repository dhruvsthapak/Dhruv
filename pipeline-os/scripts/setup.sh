#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."

if [ ! -f .env ]; then
  cp .env.example .env
  TOKEN=$(python3 -c "import secrets; print(secrets.token_hex(24))")
  # portable in-place sed for macOS/Linux
  sed -i.bak "s/^BEARER_TOKEN=.*/BEARER_TOKEN=${TOKEN}/" .env && rm -f .env.bak
  echo "Generated .env with a fresh BEARER_TOKEN."
fi

echo "==> Backend: creating venv and installing dependencies"
python3 -m venv backend/.venv
backend/.venv/bin/pip install --quiet --upgrade pip
backend/.venv/bin/pip install --quiet -e backend
mkdir -p backend/data/backups

echo "==> Frontend: installing dependencies"
if [ ! -f frontend/.env ]; then
  cp frontend/.env.example frontend/.env
  TOKEN_VALUE=$(grep '^BEARER_TOKEN=' .env | cut -d= -f2)
  sed -i.bak "s/^VITE_API_TOKEN=.*/VITE_API_TOKEN=${TOKEN_VALUE}/" frontend/.env && rm -f frontend/.env.bak
fi
(cd frontend && npm install)

echo "==> Seeding database"
backend/.venv/bin/python scripts/seed.py

echo "Setup complete. Run 'make dev' to start the dashboard."
