import { NavLink, useNavigate } from 'react-router-dom';
import { useAuth } from '../../context/AuthContext';
import {
    FiHome, FiUsers, FiBookOpen, FiCalendar, FiClipboard,
    FiDollarSign, FiBook, FiGrid, FiClock, FiShield,
    FiLogOut, FiUser, FiLayers, FiUserCheck, FiBarChart2
} from 'react-icons/fi';
import './Sidebar.css';

const nav = [
    { path: '/', label: 'Overview', icon: <FiHome />, end: true },
    { section: 'People' },
    { path: '/students', label: 'Students', icon: <FiUsers /> },
    { path: '/faculty', label: 'Faculty', icon: <FiUserCheck /> },
    { path: '/staff', label: 'Staff', icon: <FiUser /> },
    { path: '/guardians', label: 'Guardians', icon: <FiUsers /> },
    { section: 'Academics' },
    { path: '/departments', label: 'Departments', icon: <FiLayers /> },
    { path: '/programs', label: 'Programs', icon: <FiGrid /> },
    { path: '/courses', label: 'Courses', icon: <FiBookOpen /> },
    { path: '/subjects', label: 'Subjects', icon: <FiBook /> },
    { path: '/enrollments', label: 'Enrollments', icon: <FiClipboard /> },
    { section: 'Operations' },
    { path: '/attendance', label: 'Attendance', icon: <FiCalendar /> },
    { path: '/timetable', label: 'Timetable', icon: <FiClock /> },
    { path: '/exams', label: 'Exams', icon: <FiClipboard /> },
    { path: '/results', label: 'Results', icon: <FiBarChart2 /> },
    { section: 'Services' },
    { path: '/finance', label: 'Finance', icon: <FiDollarSign /> },
    { path: '/library', label: 'Library', icon: <FiBook /> },
    { path: '/hostels', label: 'Hostels', icon: <FiHome /> },
    { section: 'Settings' },
    { path: '/roles', label: 'Roles & Access', icon: <FiShield /> },
];

export default function Sidebar() {
    const { user, logout } = useAuth();
    const navigate = useNavigate();

    return (
        <aside className="sidebar">
            <div className="sb-header">
                <div className="sb-logo">
                    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round">
                        <path d="M22 10v6M2 10l10-5 10 5-10 5z" />
                        <path d="M6 12v5c0 1.1 2.7 3 6 3s6-1.9 6-3v-5" />
                    </svg>
                </div>
                <div>
                    <div className="sb-brand">CampusFlow</div>
                    <div className="sb-sub">Management System</div>
                </div>
            </div>

            <nav className="sb-nav">
                {nav.map((item, i) =>
                    item.section ? (
                        <div key={i} className="sb-section">{item.section}</div>
                    ) : (
                        <NavLink
                            key={item.path}
                            to={item.path}
                            end={item.end}
                            className={({ isActive }) => `sb-link ${isActive ? 'active' : ''}`}
                        >
                            <span className="sb-icon">{item.icon}</span>
                            {item.label}
                        </NavLink>
                    )
                )}
            </nav>

            <div className="sb-footer">
                <div className="sb-user">
                    <div className="sb-avatar">{(user?.full_name || user?.email || 'U')[0].toUpperCase()}</div>
                    <div className="sb-user-info">
                        <div className="sb-user-name">{user?.full_name || 'User'}</div>
                        <div className="sb-user-role">{user?.role || 'Admin'}</div>
                    </div>
                </div>
                <button className="sb-logout" onClick={() => { logout(); navigate('/login'); }} title="Sign out">
                    <FiLogOut size={15} />
                </button>
            </div>
        </aside>
    );
}
