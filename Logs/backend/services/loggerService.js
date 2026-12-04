
import ErrorModel from "../models/Error.js";

const ALLOWED_LEVELS = ["ERROR", "WARNING", "INFO"];

const loggerService = {
    log(data) {
        if (!data.project || !data.component || !data.message) {
            throw new Error("Informations de journalisation incomplètes");
        }

        const level = String(data.level || "ERROR").toUpperCase();

        if (!ALLOWED_LEVELS.includes(level)) {
            throw new Error("Niveau de journalisation invalide");
        }

        return ErrorModel.create({
            project: String(data.project).slice(0, 100),
            component: String(data.component).slice(0, 100),
            level,
            message: String(data.message).slice(0, 2000),
            stack: data.stack
                ? String(data.stack).slice(0, 10000)
                : null,
            source: data.source
                ? String(data.source).slice(0, 500)
                : null
        });
    }
};

export default loggerService;
