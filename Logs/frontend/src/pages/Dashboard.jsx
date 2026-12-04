
import { useEffect, useState } from "react";
import { getStats, getErrors, logout } from "../services/api";
import { Activity, AlertTriangle, LogOut, RefreshCw } from "lucide-react";

export default function Dashboard({ onLogout }) {
    const [stats, setStats] = useState({});
    const [errors, setErrors] = useState([]);
    const [loading, setLoading] = useState(true);
    const [message, setMessage] = useState("");

    async function loadData() {
        setLoading(true);
        setMessage("");

        try {
            const [statsData, errorsData] = await Promise.all([
                getStats(),
                getErrors()
            ]);

            setStats(statsData.data || statsData.stats || statsData);
            setErrors(errorsData.errors || errorsData.data || []);
        } catch (error) {
            setMessage(error.message || "Impossible de charger les données.");
        } finally {
            setLoading(false);
        }
    }

    useEffect(() => {
        loadData();

        const interval = setInterval(() => {
            loadData();
        }, 5000);

        return () => clearInterval(interval);
    }, []);

    async function handleLogout() {
        try {
            await logout();
        } finally {
            onLogout();
        }
    }

    return (
        <main className="dashboard-page">
            <header className="dashboard-header">
                <div className="dashboard-brand">
                    <Activity size={30} />
                    <div>
                        <h1>Logs Center</h1>
                        <p>Supervision des applications</p>
                    </div>
                </div>

                <button className="logout-button" onClick={handleLogout}>
                    <LogOut size={18} />
                    Déconnexion
                </button>
            </header>

            <section className="dashboard-content">
                <div className="dashboard-title">
                    <div>
                        <h2>Tableau de bord</h2>
                        <p>Vue générale des erreurs collectées</p>
                    </div>

                    <button className="refresh-button" onClick={loadData}>
                        <RefreshCw size={17} />
                        Actualiser
                    </button>
                </div>

                <div className="stats-grid">
                    <article className="stat-card">
                        <span>Erreurs totales</span>
                        <strong>{stats.total ?? 0}</strong>
                    </article>

                    <article className="stat-card">
                        <span>Erreurs aujourd'hui</span>
                        <strong>{stats.today ?? 0}</strong>
                    </article>
                </div>

                <section className="errors-panel">
                    <h3>
                        <AlertTriangle size={20} />
                        Dernières erreurs
                    </h3>

                    {loading && <p>Chargement des données...</p>}

                    {message && <p className="login-error">{message}</p>}

                    {!loading && !message && errors.length === 0 && (
                        <p>Aucune erreur enregistrée pour le moment.</p>
                    )}

                    {!loading && errors.length > 0 && (
                        <div className="table-wrapper">
                            <table>
                                <thead>
                                    <tr>
                                        <th>Date</th>
                                        <th>Projet</th>
                                        <th>Composant</th>
                                        <th>Niveau</th>
                                        <th>Message</th>
                                    </tr>
                                </thead>

                                <tbody>
                                    {errors.map((error) => (
                                        <tr key={error.id}>
                                            <td>
                                                {error.created_at
                                                    ? new Date(error.created_at).toLocaleString("fr-FR")
                                                    : "—"}
                                            </td>
                                            <td>{error.project}</td>
                                            <td>{error.component}</td>
                                            <td>
                                                <span className="level-badge">
                                                    {error.level}
                                                </span>
                                            </td>
                                            <td>{error.message}</td>
                                        </tr>
                                    ))}
                                </tbody>
                            </table>
                        </div>
                    )}
                </section>
            </section>
        </main>
    );
}
