import { createContext, useContext, useState, useEffect } from 'react';
import api from '../services/api';

const AuthContext = createContext(null);

export function AuthProvider({ children }) {
    const [user, setUser] = useState(() => {
        const saved = localStorage.getItem('ums_user');
        return saved ? JSON.parse(saved) : null;
    });
    const [loading, setLoading] = useState(false);

    const login = async (email, password) => {
        const data = await api.login({ email, password });
        localStorage.setItem('ums_token', data.access_token);
        localStorage.setItem('ums_user', JSON.stringify(data.user));
        setUser(data.user);
        return data;
    };

    const register = async (email, password, full_name, role) => {
        const data = await api.register({ email, password, full_name, role });
        localStorage.setItem('ums_token', data.access_token);
        localStorage.setItem('ums_user', JSON.stringify(data.user));
        setUser(data.user);
        return data;
    };

    const logout = () => {
        localStorage.removeItem('ums_token');
        localStorage.removeItem('ums_user');
        setUser(null);
    };

    const isAuthenticated = !!user;

    return (
        <AuthContext.Provider value={{ user, login, register, logout, isAuthenticated, loading }}>
            {children}
        </AuthContext.Provider>
    );
}

export function useAuth() {
    const context = useContext(AuthContext);
    if (!context) throw new Error('useAuth must be used within AuthProvider');
    return context;
}
