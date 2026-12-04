
const API_URL = import.meta.env.VITE_API_URL || "http://localhost:3000/api";

async function request(endpoint, options = {}) {
    const response = await fetch(`${API_URL}${endpoint}`, {
        credentials: "include",
        headers: {
            "Content-Type": "application/json",
            ...options.headers,
        },
        ...options,
    });

    const data = await response.json().catch(() => ({}));

    if (!response.ok) {
        throw new Error(data.message || "Une erreur est survenue.");
    }

    return data;
}

// AUTHENTIFICATION

export async function login(username, password) {
    return request("/auth/login", {
        method: "POST",
        body: JSON.stringify({ username, password }),
    });
}

export async function logout() {
    return request("/auth/logout", {
        method: "POST",
    });
}

export async function getMe() {
    return request("/auth/me");
}

// ERREURS

export async function getErrors(filters = {}) {
    const params = new URLSearchParams();

    Object.entries(filters).forEach(([key, value]) => {
        if (value !== undefined && value !== null && value !== "") {
            params.set(key, value);
        }
    });

    return request(`/errors?${params.toString()}`);
}

export async function getStats() {
    return request("/errors/stats");
}

export async function getError(id) {
    return request(`/errors/${id}`);
}

export async function deleteError(id) {
    return request(`/errors/${id}`, {
        method: "DELETE",
    });
}
