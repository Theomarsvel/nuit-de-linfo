
import Database from "better-sqlite3";
import path from "node:path";
import { fileURLToPath } from "node:url";
import fs from "node:fs";

const __dirname = path.dirname(fileURLToPath(import.meta.url));

const databaseDirectory = path.join(__dirname, "../database");

if (!fs.existsSync(databaseDirectory)) {
    fs.mkdirSync(databaseDirectory, { recursive: true });
}

const db = new Database(
    path.join(databaseDirectory, "logs.db")
);

db.pragma("journal_mode = WAL");
db.pragma("foreign_keys = ON");

db.exec(`
  CREATE TABLE IF NOT EXISTS errors (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project TEXT NOT NULL,
    component TEXT NOT NULL,
    level TEXT NOT NULL DEFAULT 'ERROR',
    message TEXT NOT NULL,
    stack TEXT,
    source TEXT,
    created_at TEXT NOT NULL DEFAULT (
      strftime('%Y-%m-%dT%H:%M:%fZ', 'now')
    )
  );

  CREATE INDEX IF NOT EXISTS idx_errors_created
  ON errors(created_at);

  CREATE INDEX IF NOT EXISTS idx_errors_project
  ON errors(project);

  CREATE INDEX IF NOT EXISTS idx_errors_level
  ON errors(level);
`);

export default db;
