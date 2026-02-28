import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import {
    FiUsers, FiUserCheck, FiBookOpen, FiLayers,
    FiDollarSign, FiBook, FiHome, FiClipboard,
    FiArrowUpRight, FiCalendar, FiBarChart2
} from 'react-icons/fi';
import api from '../../services/api';
import { useAuth } from '../../context/AuthContext';
import './Dashboard.css';

const statCards = [
    { key: 'total_students', label: 'Students', icon: <FiUsers />, bg: '--violet-50', fg: '--primary-600' },
    { key: 'total_faculty', label: 'Faculty', icon: <FiUserCheck />, bg: '--blue-50', fg: '--blue-500' },
    { key: 'total_departments', label: 'Departments', icon: <FiLayers />, bg: '--teal-50', fg: '--teal-500' },
    { key: 'total_courses', label: 'Courses', icon: <FiBookOpen />, bg: '--orange-50', fg: '--orange-500' },
    { key: 'total_enrollments', label: 'Enrollments', icon: <FiClipboard />, bg: '--rose-50', fg: '--rose-500' },
    { key: 'total_books', label: 'Library', icon: <FiBook />, bg: '--cyan-50', fg: '--cyan-500' },
    { key: 'total_exams', label: 'Exams', icon: <FiBarChart2 />, bg: '--amber-50', fg: '--amber-500' },
    { key: 'total_fee_payments', label: 'Payments', icon: <FiDollarSign />, bg: '--green-50', fg: '--green-500' },
];

const quickLinks = [
    { label: 'Students', path: '/students', icon: <FiUsers />, desc: 'Manage student records and profiles', color: '--primary-500' },
    { label: 'Faculty', path: '/faculty', icon: <FiUserCheck />, desc: 'Faculty profiles, designations & details', color: '--blue-500' },
    { label: 'Courses', path: '/courses', icon: <FiBookOpen />, desc: 'Browse and manage the course catalog', color: '--teal-500' },
    { label: 'Attendance', path: '/attendance', icon: <FiCalendar />, desc: 'Track and manage daily attendance', color: '--orange-500' },
    { label: 'Exams', path: '/exams', icon: <FiClipboard />, desc: 'Schedules, centers, and exam management', color: '--rose-500' },
    { label: 'Finance', path: '/finance', icon: <FiDollarSign />, desc: 'Fee collection, payments, and refunds', color: '--green-500' },
    { label: 'Library', path: '/library', icon: <FiBook />, desc: 'Books, issues, returns, and categories', color: '--cyan-500' },
    { label: 'Hostels', path: '/hostels', icon: <FiHome />, desc: 'Hostel rooms, allocations & management', color: '--amber-500' },
];

export default function Dashboard() {
    const [data, setData] = useState({});
    const [loading, setLoading] = useState(true);
    const navigate = useNavigate();
    const { user } = useAuth();

    useEffect(() => {
        api.getStats().then(setData).catch(() => { }).finally(() => setLoading(false));
    }, []);

    const hour = new Date().getHours();
    const greeting = hour < 12 ? 'Good morning' : hour < 17 ? 'Good afternoon' : 'Good evening';

    return (
        <div className="dashboard">
            <div className="dash-welcome">
                <div>
                    <h1 className="page-title">{greeting}, {user?.full_name?.split(' ')[0] || 'there'} 👋</h1>
                    <p className="page-subtitle">Here's what's happening across your campus today.</p>
                </div>
            </div>

            {/* Stats */}
            <div className="stats-grid">
                {statCards.map((s) => (
                    <div key={s.key} className="stat-card">
                        <div className="stat-card-top">
                            <span className="stat-card-label">{s.label}</span>
                            <div className="stat-card-icon" style={{ background: `var(${s.bg})`, color: `var(${s.fg})` }}>
                                {s.icon}
                            </div>
                        </div>
                        <div className="stat-card-value">
                            {loading
                                ? <div className="skeleton" style={{ width: 56, height: 28 }} />
                                : (data[s.key] ?? 0).toLocaleString()}
                        </div>
                    </div>
                ))}
            </div>

            {/* Quick access */}
            <div className="dash-section">
                <h2 className="dash-title">Quick access</h2>
                <div className="quick-grid">
                    {quickLinks.map((q) => (
                        <button key={q.path} className="quick-card" onClick={() => navigate(q.path)}>
                            <div className="qc-left">
                                <span className="qc-icon" style={{ color: `var(${q.color})` }}>{q.icon}</span>
                                <div>
                                    <span className="qc-label">{q.label}</span>
                                    <span className="qc-desc">{q.desc}</span>
                                </div>
                            </div>
                            <FiArrowUpRight className="qc-arrow" />
                        </button>
                    ))}
                </div>
            </div>
        </div>
    );
}
