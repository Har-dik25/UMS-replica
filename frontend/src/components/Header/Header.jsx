import { NavLink, useNavigate, useLocation } from 'react-router-dom';
import { useAuth } from '../../context/AuthContext';
import { useState, useRef, useEffect } from 'react';
import {
    FiHome, FiUsers, FiBookOpen, FiCalendar, FiClipboard,
    FiDollarSign, FiBook, FiGrid, FiClock, FiShield,
    FiLogOut, FiUser, FiLayers, FiUserCheck, FiBarChart2,
    FiChevronDown, FiMenu, FiX
} from 'react-icons/fi';
import './Header.css';

const groups = [
    {
        label: 'People',
        items: [
            { path: '/students', label: 'Students', icon: <FiUsers /> },
            { path: '/faculty', label: 'Faculty', icon: <FiUserCheck /> },
            { path: '/staff', label: 'Staff', icon: <FiUser /> },
            { path: '/guardians', label: 'Guardians', icon: <FiUsers /> },
        ],
    },
    {
        label: 'Academics',
        items: [
            { path: '/departments', label: 'Departments', icon: <FiLayers /> },
            { path: '/programs', label: 'Programs', icon: <FiGrid /> },
            { path: '/courses', label: 'Courses', icon: <FiBookOpen /> },
            { path: '/subjects', label: 'Subjects', icon: <FiBook /> },
            { path: '/enrollments', label: 'Enrollments', icon: <FiClipboard /> },
        ],
    },
    {
        label: 'Operations',
        items: [
            { path: '/attendance', label: 'Attendance', icon: <FiCalendar /> },
            { path: '/timetable', label: 'Timetable', icon: <FiClock /> },
            { path: '/exams', label: 'Exams', icon: <FiClipboard /> },
            { path: '/results', label: 'Results', icon: <FiBarChart2 /> },
        ],
    },
    {
        label: 'Services',
        items: [
            { path: '/finance', label: 'Finance', icon: <FiDollarSign /> },
            { path: '/library', label: 'Library', icon: <FiBook /> },
            { path: '/hostels', label: 'Hostels', icon: <FiHome /> },
            { path: '/roles', label: 'Roles', icon: <FiShield /> },
        ],
    },
];

function Dropdown({ label, items, closeAll }) {
    const [open, setOpen] = useState(false);
    const ref = useRef(null);
    const location = useLocation();
    const isActive = items.some((i) => location.pathname === i.path);

    useEffect(() => {
        const handler = (e) => { if (ref.current && !ref.current.contains(e.target)) setOpen(false); };
        document.addEventListener('mousedown', handler);
        return () => document.removeEventListener('mousedown', handler);
    }, []);

    return (
        <div className="hdr-dropdown" ref={ref}>
            <button
                className={`hdr-trigger ${isActive ? 'active' : ''}`}
                onClick={() => setOpen(!open)}
            >
                {label}
                <FiChevronDown className={`hdr-chev ${open ? 'open' : ''}`} />
            </button>
            {open && (
                <div className="hdr-menu">
                    {items.map((item) => (
                        <NavLink
                            key={item.path}
                            to={item.path}
                            className={({ isActive }) => `hdr-menu-item ${isActive ? 'active' : ''}`}
                            onClick={() => { setOpen(false); closeAll?.(); }}
                        >
                            <span className="hdr-menu-icon">{item.icon}</span>
                            {item.label}
                        </NavLink>
                    ))}
                </div>
            )}
        </div>
    );
}

export default function Header() {
    const { user, logout } = useAuth();
    const navigate = useNavigate();
    const [mobileOpen, setMobileOpen] = useState(false);
    const [userOpen, setUserOpen] = useState(false);
    const userRef = useRef(null);

    useEffect(() => {
        const handler = (e) => { if (userRef.current && !userRef.current.contains(e.target)) setUserOpen(false); };
        document.addEventListener('mousedown', handler);
        return () => document.removeEventListener('mousedown', handler);
    }, []);

    const handleLogout = () => {
        logout();
        navigate('/login');
    };

    return (
        <header className="app-header">
            <div className="hdr-inner">
                {/* Brand */}
                <NavLink to="/" className="hdr-brand">
                    <div className="hdr-logo">
                        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round">
                            <path d="M22 10v6M2 10l10-5 10 5-10 5z" />
                            <path d="M6 12v5c0 1.1 2.7 3 6 3s6-1.9 6-3v-5" />
                        </svg>
                    </div>
                    <span className="hdr-brand-text">CampusFlow</span>
                </NavLink>

                {/* Desktop nav */}
                <nav className={`hdr-nav ${mobileOpen ? 'mobile-open' : ''}`}>
                    <NavLink to="/" end className={({ isActive }) => `hdr-link ${isActive ? 'active' : ''}`}
                        onClick={() => setMobileOpen(false)}>
                        Overview
                    </NavLink>
                    {groups.map((g) => (
                        <Dropdown key={g.label} label={g.label} items={g.items} closeAll={() => setMobileOpen(false)} />
                    ))}
                </nav>

                {/* Right side */}
                <div className="hdr-right">
                    {/* User menu */}
                    <div className="hdr-user-wrap" ref={userRef}>
                        <button className="hdr-user-btn" onClick={() => setUserOpen(!userOpen)}>
                            <div className="hdr-avatar">
                                {(user?.full_name || user?.email || 'U')[0].toUpperCase()}
                            </div>
                            <FiChevronDown className={`hdr-chev small ${userOpen ? 'open' : ''}`} />
                        </button>
                        {userOpen && (
                            <div className="hdr-user-menu">
                                <div className="hdr-user-info">
                                    <div className="hdr-user-name">{user?.full_name || 'User'}</div>
                                    <div className="hdr-user-email">{user?.email || ''}</div>
                                </div>
                                <div className="hdr-user-divider" />
                                <button className="hdr-user-item logout" onClick={handleLogout}>
                                    <FiLogOut size={14} />
                                    Sign out
                                </button>
                            </div>
                        )}
                    </div>

                    {/* Mobile toggle */}
                    <button className="hdr-mobile-btn" onClick={() => setMobileOpen(!mobileOpen)}>
                        {mobileOpen ? <FiX size={20} /> : <FiMenu size={20} />}
                    </button>
                </div>
            </div>
        </header>
    );
}
