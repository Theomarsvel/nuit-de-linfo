
import "dotenv/config";
import app from "./app.js";

const PORT = process.env.PORT || 3000;

if (
    !process.env.SESSION_SECRET ||
    !process.env.ADMIN_USERNAME ||
    !process.env.ADMIN_PASSWORD ||
    !process.env.LOG_API_KEY
) {
    throw new Error("Configuration .env incomplète");
}

app.listen(PORT, () => {
    console.log(`Logs Center démarré sur le port ${PORT}`);
});
