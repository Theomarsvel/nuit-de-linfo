
import express from "express";
import cors from "cors";
import session from "express-session";

import errorRoutes from "./routes/errorRoutes.js";
import authRoutes from "./routes/authRoutes.js";
import { errorMiddleware } from "./middleware/errorMiddleware.js";

const app = express();

app.use(cors({
    origin: process.env.FRONTEND_URL || "http://localhost:5173",
    credentials: true
}));

app.use(express.json({ limit: "50kb" }));

app.use(session({
    name: "logs.sid",

    secret: process.env.SESSION_SECRET,

    resave: false,
    saveUninitialized: false,

    cookie: {
        httpOnly: true,
        secure: process.env.NODE_ENV === "production",
        sameSite: "lax",
        maxAge: 1000 * 60 * 60 * 4
    }
}));

app.get("/api/health", (req, res) => {
    res.json({
        success: true,
        message: "Logs Center opérationnel"
    });
});

app.use("/api/errors", errorRoutes);
app.use("/api/auth", authRoutes);

app.use((req, res) => {
    res.status(404).json({
        success: false,
        message: "Route introuvable"
    });
});

app.use(errorMiddleware);

export default app;
