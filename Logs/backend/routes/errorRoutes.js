
import express from "express";
import errorController from "../controllers/errorController.js";
import {
    requireAuth,
    requireApiKey
} from "../middleware/authMiddleware.js";

const router = express.Router();

// Transmission des erreurs par les projets
router.post(
    "/",
    requireApiKey,
    errorController.create
);

// Consultation réservée à l'administrateur
router.get("/", requireAuth, errorController.getAll);
router.get("/stats", requireAuth, errorController.getStats);
router.get("/:id", requireAuth, errorController.getOne);
router.delete("/:id", requireAuth, errorController.delete);

export default router;
