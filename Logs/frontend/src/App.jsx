
import { useEffect, useState } from "react";
import Login from "./pages/Login";
import Dashboard from "./pages/Dashboard";
import { getMe } from "./services/api";

function App() {
    const [authenticated, setAuthenticated] = useState(false);
    const [checking, setChecking] = useState(true);

    useEffect(() => {
        getMe()
            .then(() => setAuthenticated(true))
            .catch(() => setAuthenticated(false))
            .finally(() => setChecking(false));
    }, []);

    if (checking) {
        return <div className="loading-screen">Chargement de Logs Center...</div>;
    }

    return authenticated ? (
        <Dashboard onLogout={() => setAuthenticated(false)} />
    ) : (
        <Login onLogin={() => setAuthenticated(true)} />
    );
}

export default App;
