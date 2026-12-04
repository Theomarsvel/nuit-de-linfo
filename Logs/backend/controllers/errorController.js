
import ErrorModel from "../models/Error.js";
import loggerService from "../services/loggerService.js";

const errorController = {
    async create(req, res, next) {
        try {
            const error = loggerService.log(req.body);

            res.status(201).json({
                success: true,
                message: "Erreur enregistrée",
                data: error
            });
        } catch (error) {
            next(error);
        }
    },

    getAll(req, res, next) {
        try {
            const errors = ErrorModel.findAll({
                project: req.query.project,
                level: req.query.level,
                search: req.query.search,
                limit: Math.min(
                    Math.max(Number(req.query.limit) || 100, 1),
                    500
                )
            });

            res.json({
                success: true,
                data: errors
            });
        } catch (error) {
            next(error);
        }
    },

    getStats(req, res, next) {
        try {
            res.json({
                success: true,
                data: ErrorModel.getStats()
            });
        } catch (error) {
            next(error);
        }
    },

    getOne(req, res, next) {
        try {
            const error = ErrorModel.findById(
                Number(req.params.id)
            );

            if (!error) {
                return res.status(404).json({
                    success: false,
                    message: "Erreur introuvable"
                });
            }

            res.json({ success: true, data: error });
        } catch (error) {
            next(error);
        }
    },

    delete(req, res, next) {
        try {
            const changes = ErrorModel.delete(
                Number(req.params.id)
            );

            if (!changes) {
                return res.status(404).json({
                    success: false,
                    message: "Erreur introuvable"
                });
            }

            res.json({
                success: true,
                message: "Erreur supprimée"
            });
        } catch (error) {
            next(error);
        }
    }
};

export default errorController;
