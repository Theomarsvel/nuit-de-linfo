
import { useState } from "react";
import { Activity, Lock, User } from "lucide-react";
import { login } from "../services/api";

export default function Login({ onLogin }) {
    const [username, setUsername] = useState("");
    const [password, setPassword] = useState("");
    const [error, setError] = useState("");
    const [loading, setLoading] = useState(false);

    async function handleSubmit(e) {
        e.preventDefault();
        setError("");
        setLoading(true);

        try {
            await login(username, password);
            onLogin();
        } catch (err) {
            setError(err.message || "Identifiants incorrects.");
        } finally {
            setLoading(false);
        }
    }

    return (
        <main className="login-page">
            <form className="login-card" onSubmit={handleSubmit}>
                <div className="login-logo">
                    <Activity size={38} />
                </div>

                <h1>Logs Center</h1>
                <p>Plateforme de supervision et de diagnostic</p>

                <label>Identifiant</label>
                <div className="login-input">
                    <User size={18} />
                    <input
                        value={username}
                        onChange={(e) => setUsername(e.target.value)}
                        placeholder="Votre identifiant"
                        required
                    />
                </div>

                <label>Mot de passe</label>
                <div className="login-input">
                    <Lock size={18} />
                    <input
                        type="password"
                        value={password}
                        onChange={(e) => setPassword(e.target.value)}
                        placeholder="Votre mot de passe"
                        required
                    />
                </div>

                {error && <div className="login-error">{error}</div>}

                <button type="submit" disabled={loading}>
                    {loading ? "Connexion..." : "Se connecter"}
                </button>

                <small>Accès réservé aux administrateurs</small>
            </form>
        </main>
    );
}
