
import db from "../config/database.js";

const ErrorModel = {
    create(data) {
        const statement = db.prepare(`
      INSERT INTO errors (
        project,
        component,
        level,
        message,
        stack,
        source
      )
      VALUES (?, ?, ?, ?, ?, ?)
    `);

        const result = statement.run(
            data.project,
            data.component,
            data.level,
            data.message,
            data.stack || null,
            data.source || null
        );

        return this.findById(result.lastInsertRowid);
    },

    findById(id) {
        return db.prepare(
            "SELECT * FROM errors WHERE id = ?"
        ).get(id);
    },

    findAll(filters = {}) {
        let sql = "SELECT * FROM errors WHERE 1=1";
        const params = [];

        if (filters.project) {
            sql += " AND project = ?";
            params.push(filters.project);
        }

        if (filters.level) {
            sql += " AND level = ?";
            params.push(filters.level);
        }

        if (filters.search) {
            sql += " AND (message LIKE ? OR component LIKE ?)";
            params.push(
                `%${filters.search}%`,
                `%${filters.search}%`
            );
        }

        sql += " ORDER BY created_at DESC LIMIT ?";
        params.push(filters.limit || 100);

        return db.prepare(sql).all(...params);
    },

    getStats() {
        return {
            total: db.prepare(
                "SELECT COUNT(*) AS total FROM errors"
            ).get().total,

            today: db.prepare(`
        SELECT COUNT(*) AS total
        FROM errors
        WHERE date(created_at) = date('now')
      `).get().total,

            byLevel: db.prepare(`
        SELECT level, COUNT(*) AS total
        FROM errors
        GROUP BY level
      `).all(),

            byProject: db.prepare(`
        SELECT project, COUNT(*) AS total
        FROM errors
        GROUP BY project
        ORDER BY total DESC
      `).all()
        };
    },

    delete(id) {
        return db.prepare(
            "DELETE FROM errors WHERE id = ?"
        ).run(id).changes;
    },

    deleteOlderThan(days = 30) {
        return db.prepare(`
      DELETE FROM errors
      WHERE created_at < datetime('now', ?)
    `).run(`-${days} days`).changes;
    }
};

export default ErrorModel;
