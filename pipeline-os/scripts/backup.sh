#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."

DB_PATH="backend/data/pipeline.db"
BACKUP_DIR="backend/data/backups"
STAMP=$(date +%Y%m%d-%H%M%S)

mkdir -p "$BACKUP_DIR"
if [ -f "$DB_PATH" ]; then
  cp "$DB_PATH" "$BACKUP_DIR/pipeline-${STAMP}.db"
  echo "Backed up to $BACKUP_DIR/pipeline-${STAMP}.db"
else
  echo "No database found at $DB_PATH yet — nothing to back up."
  exit 0
fi

# keep the 14 most recent backups
ls -1t "$BACKUP_DIR"/pipeline-*.db 2>/dev/null | tail -n +15 | xargs -r rm --
