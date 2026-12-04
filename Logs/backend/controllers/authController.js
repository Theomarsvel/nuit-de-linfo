
const authController = {
    login(req, res) {
        const { username, password } = req.body;

        if (
            username !== process.env.ADMIN_USERNAME ||
            password !== process.env.ADMIN_PASSWORD
        ) {
            return res.status(401).json({
                success: false,
                message: "Identifiants incorrects"
            });
        }

        req.session.authenticated = true;

        res.json({
            success: true,
            message: "Connexion réussie"
        });
    },

    logout(req, res) {
        req.session.destroy((error) => {
            if (error) {
                return res.status(500).json({
                    success: false,
                    message: "Erreur lors de la déconnexion"
                });
            }

            res.clearCookie("logs.sid");

            res.json({
                success: true,
                message: "Déconnexion réussie"
            });
        });
    },

    me(req, res) {
        res.json({
            authenticated: Boolean(req.session.authenticated)
        });
    }
};

export default authController;
