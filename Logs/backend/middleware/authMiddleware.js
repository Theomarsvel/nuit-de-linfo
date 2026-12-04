
export function requireAuth(req, res, next) {
    if (!req.session?.authenticated) {
        return res.status(401).json({
            success: false,
            message: "Authentification nécessaire"
        });
    }

    next();
}

export function requireApiKey(req, res, next) {
    const apiKey = req.get("x-api-key");

    if (!apiKey || apiKey !== process.env.LOG_API_KEY) {
        return res.status(401).json({
            success: false,
            message: "Clé API invalide"
        });
    }

    next();
}
