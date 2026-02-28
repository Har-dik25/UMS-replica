import { NavLink, useNavigate, useLocation } from 'react-router-dom';
import { useAuth } from '../../context/AuthContext';
import { useState, useRef, useEffect } from 'react';
import {
    FiHome, FiUsers, FiBookOpen, FiCalendar, FiClipboard,
    FiDollarSign, FiBook, FiGrid, FiClock, FiShield,
    FiLogOut, FiChevronDown, FiUser, FiLayers, FiUserCheck,
    FiMenu, FiX
} from 'react-icons/fi';
import './TopNav.css';

const navGroups = [
    {
        label: 'People',
        icon: <FiUsers />,
        items: [
            { path: '/students', label: 'Students', icon: <FiUsers /> },
            { path: '/faculty', label: 'Faculty', icon: <FiUserCheck /> },
            { path: '/staff', label: 'Staff', icon: <FiUser /> },
            { path: '/guardians', label: 'Guardians', icon: <FiUsers /> },
        ],
    },
    {
        label: 'Academics',
        icon: <FiBookOpen />,
        items: [
            { path: '/departments', label: 'Departments', icon: <FiLayers /> },
            { path: '/programs', label: 'Programs', icon: <FiGrid /> },
            { path: '/courses', label: 'Courses', icon: <FiBookOpen /> },
            { path: '/subjects', label: 'Subjects', icon: <FiBook /> },
            { path: '/enrollments', label: 'Enrollments', icon: <FiClipboard /> },
        ],
    },
    {
        label: 'Management',
        icon: <FiCalendar />,
        items: [
            { path: '/attendance', label: 'Attendance', icon: <FiCalendar /> },
            { path: '/timetable', label: 'Timetable', icon: <FiClock /> },
            { path: '/exams', label: 'Exams', icon: <FiClipboard /> },
            { path: '/results', label: 'Results', icon: <FiBookOpen /> },
        ],
    },
    {
        label: 'Services',
        icon: <FiDollarSign />,
        items: [
            { path: '/finance', label: 'Finance', icon: <FiDollarSign /> },
            { path: '/library', label: 'Library', icon: <FiBook /> },
            { path: '/hostels', label: 'Hostels', icon: <FiHome /> },
            { path: '/roles', label: 'Roles & Perms', icon: <FiShield /> },
        ],
    },
];

function Dropdown({ group }) {
    const [open, setOpen] = useState(false);
    const ref = useRef(null);
    const location = useLocation();
    const isActive = group.items.some((i) => location.pathname === i.path);

    useEffect(() => {
        const handleClick = (e) => {
            if (ref.current && !ref.current.contains(e.target)) setOpen(false);
        };
        document.addEventListener('mousedown', handleClick);
        return () => document.removeEventListener('mousedown', handleClick);
    }, []);

    return (
        <div className={`nav-dropdown ${open ? 'open' : ''}`} ref={ref}>
            <button
                className={`nav-dropdown-trigger ${isActive ? 'active' : ''}`}
                onClick={() => setOpen(!open)}
            >
                {group.icon}
                <span>{group.label}</span>
                <FiChevronDown className={`chevron ${open ? 'rotated' : ''}`} />
            </button>
            {open && (
                <div className="nav-dropdown-menu">
                    {group.items.map((item) => (
                        <NavLink
                            key={item.path}
                            to={item.path}
                            className={({ isActive }) => `dropdown-item ${isActive ? 'active' : ''}`}
                            onClick={() => setOpen(false)}
                        >
                            {item.icon}
                            <span>{item.label}</span>
                        </NavLink>
                    ))}
                </div>
            )}
        </div>
    );
}

export default function TopNav() {
    const { user, logout } = useAuth();
    const navigate = useNavigate();
    const [mobileOpen, setMobileOpen] = useState(false);

    const handleLogout = () => {
        logout();
        navigate('/login');
    };

    return (
        <header className="top-nav">
            <div className="top-nav-inner">
                {/* Brand */}
                <NavLink to="/" className="nav-brand">
                    <div className="nav-brand-icon">U</div>
                    <span className="nav-brand-text">UMS</span>
                </NavLink>

                {/* Mobile toggle */}
                <button className="mobile-toggle" onClick={() => setMobileOpen(!mobileOpen)}>
                    {mobileOpen ? <FiX size={22} /> : <FiMenu size={22} />}
                </button>

                {/* Nav Links */}
                <nav className={`nav-links ${mobileOpen ? 'mobile-open' : ''}`}>
                    <NavLink
                        to="/"
                        end
                        className={({ isActive }) => `nav-link ${isActive ? 'active' : ''}`}
                        onClick={() => setMobileOpen(false)}
                    >
                        <FiHome />
                        <span>Dashboard</span>
                    </NavLink>

                    {navGroups.map((g) => (
                        <Dropdown key={g.label} group={g} />
                    ))}
                </nav>

                {/* User Menu */}
                <div className="nav-user">
                    <div className="user-pill">
                        <div className="user-pill-avatar">
                            {user?.full_name?.[0] || user?.email?.[0] || 'U'}
                        </div>
                        <span className="user-pill-name">{user?.full_name || 'User'}</span>
                    </div>
                    <button className="btn-icon nav-logout" onClick={handleLogout} title="Logout">
                        <FiLogOut size={18} />
                    </button>
                </div>
            </div>
        </header>
    );
}
