
export function errorMiddleware(err, req, res, next) {
    console.error(err);

    res.status(err.status || 500).json({
        success: false,
        message: "Une erreur interne est survenue"
    });
}
