const API_URL = 'http://127.0.0.1:8000/api';

function getToken() {
    return localStorage.getItem('ums_token');
}

function authHeaders() {
    const token = getToken();
    return {
        'Content-Type': 'application/json',
        ...(token ? { Authorization: `Bearer ${token}` } : {}),
    };
}

async function request(endpoint, options = {}) {
    const res = await fetch(`${API_URL}${endpoint}`, {
        ...options,
        headers: { ...authHeaders(), ...options.headers },
    });

    if (res.status === 401) {
        localStorage.removeItem('ums_token');
        localStorage.removeItem('ums_user');
        window.location.href = '/login';
        throw new Error('Unauthorized');
    }

    const data = await res.json();
    if (!res.ok) {
        throw new Error(data.detail || 'Something went wrong');
    }
    return data;
}

const api = {
    // Auth
    login: (body) => request('/auth/login', { method: 'POST', body: JSON.stringify(body) }),
    register: (body) => request('/auth/register', { method: 'POST', body: JSON.stringify(body) }),
    getMe: () => request('/auth/me'),

    // Generic CRUD
    getAll: (resource, params = '') => request(`/${resource}${params ? '?' + params : ''}`),
    getOne: (resource, id) => request(`/${resource}/${id}`),
    create: (resource, body) => request(`/${resource}`, { method: 'POST', body: JSON.stringify(body) }),
    update: (resource, id, body) => request(`/${resource}/${id}`, { method: 'PUT', body: JSON.stringify(body) }),
    remove: (resource, id) => request(`/${resource}/${id}`, { method: 'DELETE' }),

    // Dashboard
    getStats: () => request('/dashboard/stats'),
    getRecentStudents: () => request('/dashboard/recent-students'),
    getRecentEnrollments: () => request('/dashboard/recent-enrollments'),
};

export default api;
