import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../../context/AuthContext';
import { useToast } from '../../context/ToastContext';
import './Login.css';

export default function Login() {
    const [isRegister, setIsRegister] = useState(false);
    const [email, setEmail] = useState('');
    const [password, setPassword] = useState('');
    const [fullName, setFullName] = useState('');
    const [role, setRole] = useState('admin');
    const [loading, setLoading] = useState(false);
    const { login, register } = useAuth();
    const navigate = useNavigate();
    const toast = useToast();

    const handleSubmit = async (e) => {
        e.preventDefault();
        setLoading(true);
        try {
            if (isRegister) {
                await register(email, password, fullName, role);
                toast.success('Account created!');
            } else {
                await login(email, password);
                toast.success('Welcome back!');
            }
            navigate('/');
        } catch (err) {
            toast.error(err.message);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="login-page">
            {/* Left panel */}
            <div className="login-left">
                <div className="ll-content">
                    <div className="ll-brand">
                        <div className="ll-logo">
                            <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round">
                                <path d="M22 10v6M2 10l10-5 10 5-10 5z" />
                                <path d="M6 12v5c0 1.1 2.7 3 6 3s6-1.9 6-3v-5" />
                            </svg>
                        </div>
                        <span className="ll-name">CampusFlow</span>
                    </div>
                    <h1>Manage your university,<br />all in one place.</h1>
                    <p>Students, faculty, courses, exams, finances, library — everything you need to run a modern educational institution.</p>
                    <div className="ll-features">
                        <div className="ll-feat">
                            <div className="ll-feat-num">18</div>
                            <div className="ll-feat-text">Modules</div>
                        </div>
                        <div className="ll-feat">
                            <div className="ll-feat-num">50+</div>
                            <div className="ll-feat-text">Tables</div>
                        </div>
                        <div className="ll-feat">
                            <div className="ll-feat-num">100+</div>
                            <div className="ll-feat-text">Endpoints</div>
                        </div>
                    </div>
                </div>
                <div className="ll-footer">© 2026 CampusFlow. All rights reserved.</div>
            </div>

            {/* Right form */}
            <div className="login-right">
                <div className="lr-card">
                    <h2>{isRegister ? 'Create an account' : 'Sign in'}</h2>
                    <p className="lr-desc">
                        {isRegister
                            ? 'Fill in your details to get started with CampusFlow.'
                            : 'Welcome back. Please enter your details.'}
                    </p>

                    <form onSubmit={handleSubmit} className="lr-form">
                        {isRegister && (
                            <div className="form-group">
                                <label className="form-label">Name</label>
                                <input className="form-input" type="text" placeholder="Your full name" value={fullName} onChange={(e) => setFullName(e.target.value)} required />
                            </div>
                        )}
                        <div className="form-group">
                            <label className="form-label">Email</label>
                            <input className="form-input" type="email" placeholder="name@university.edu" value={email} onChange={(e) => setEmail(e.target.value)} required />
                        </div>
                        <div className="form-group">
                            <label className="form-label">Password</label>
                            <input className="form-input" type="password" placeholder="••••••••" value={password} onChange={(e) => setPassword(e.target.value)} required minLength={6} />
                        </div>
                        {isRegister && (
                            <div className="form-group">
                                <label className="form-label">Role</label>
                                <select className="form-select" value={role} onChange={(e) => setRole(e.target.value)}>
                                    <option value="admin">Admin</option>
                                    <option value="teacher">Teacher</option>
                                    <option value="student">Student</option>
                                </select>
                            </div>
                        )}
                        <button type="submit" className="btn btn-primary lr-submit" disabled={loading}>
                            {loading ? <div className="spinner" /> : isRegister ? 'Create account' : 'Sign in'}
                        </button>
                    </form>

                    <p className="lr-switch">
                        {isRegister ? 'Already have an account? ' : "Don't have an account? "}
                        <button onClick={() => setIsRegister(!isRegister)}>
                            {isRegister ? 'Sign in' : 'Sign up'}
                        </button>
                    </p>
                </div>
            </div>
        </div>
    );
}
