import { useState, useEffect, useCallback } from 'react';
import { FiSearch, FiPlus, FiEdit2, FiTrash2, FiRefreshCw, FiDownload, FiFilter } from 'react-icons/fi';
import api from '../../services/api';
import { useToast } from '../../context/ToastContext';
import './DataPage.css';

/**
 * Reusable CRUD page for any resource.
 * Just pass title, resource name, columns, and formFields.
 */
export default function DataPage({
    title,
    subtitle,
    resource,
    columns = [],
    formFields = [],
    searchable = true,
    filters = [],
}) {
    const toast = useToast();
    const [data, setData] = useState([]);
    const [loading, setLoading] = useState(true);
    const [search, setSearch] = useState('');
    const [page, setPage] = useState(0);
    const [total, setTotal] = useState(0);
    const [showModal, setShowModal] = useState(false);
    const [editing, setEditing] = useState(null);
    const [formData, setFormData] = useState({});
    const [saving, setSaving] = useState(false);
    const [filterValues, setFilterValues] = useState({});
    const limit = 20;

    const fetchData = useCallback(async () => {
        setLoading(true);
        try {
            const params = new URLSearchParams();
            params.set('skip', page * limit);
            params.set('limit', limit);
            if (search) params.set('search', search);
            Object.entries(filterValues).forEach(([k, v]) => {
                if (v) params.set(k, v);
            });
            const res = await api.getAll(resource, params.toString());
            setData(res.data || []);
            setTotal(res.count || 0);
        } catch (err) {
            toast.error(err.message);
        } finally {
            setLoading(false);
        }
    }, [resource, page, search, filterValues]);

    useEffect(() => { fetchData(); }, [fetchData]);

    const openCreate = () => {
        setEditing(null);
        const initial = {};
        formFields.forEach((f) => (initial[f.key] = f.defaultValue || ''));
        setFormData(initial);
        setShowModal(true);
    };

    const openEdit = (row) => {
        setEditing(row);
        const initial = {};
        formFields.forEach((f) => (initial[f.key] = row[f.key] ?? ''));
        setFormData(initial);
        setShowModal(true);
    };

    const handleSave = async (e) => {
        e.preventDefault();
        setSaving(true);
        try {
            const cleaned = {};
            Object.entries(formData).forEach(([k, v]) => {
                if (v !== '' && v !== null && v !== undefined) cleaned[k] = v;
            });
            if (editing) {
                await api.update(resource, editing.id, cleaned);
                toast.success(`${title.replace(/s$/, '')} updated`);
            } else {
                await api.create(resource, cleaned);
                toast.success(`${title.replace(/s$/, '')} created`);
            }
            setShowModal(false);
            fetchData();
        } catch (err) {
            toast.error(err.message);
        } finally {
            setSaving(false);
        }
    };

    const handleDelete = async (id) => {
        if (!window.confirm('Are you sure you want to delete this record?')) return;
        try {
            await api.remove(resource, id);
            toast.success('Record deleted');
            fetchData();
        } catch (err) {
            toast.error(err.message);
        }
    };

    const totalPages = Math.ceil(total / limit);

    return (
        <div className="data-page">
            {/* Header */}
            <div className="page-header">
                <div>
                    <h1 className="page-title">{title}</h1>
                    {subtitle && <p className="page-subtitle">{subtitle}</p>}
                </div>
                <div style={{ display: 'flex', gap: 8 }}>
                    <button className="btn btn-primary" onClick={openCreate}>
                        <FiPlus /> Add New
                    </button>
                </div>
            </div>

            {/* Toolbar */}
            <div className="toolbar">
                <div className="toolbar-left">
                    {searchable && (
                        <div className="search-bar">
                            <FiSearch className="search-icon" />
                            <input
                                className="form-input"
                                placeholder={`Search ${title.toLowerCase()}...`}
                                value={search}
                                onChange={(e) => { setSearch(e.target.value); setPage(0); }}
                            />
                        </div>
                    )}
                    {filters.map((f) => (
                        <select
                            key={f.key}
                            className="form-select"
                            style={{ maxWidth: 180 }}
                            value={filterValues[f.key] || ''}
                            onChange={(e) => {
                                setFilterValues((prev) => ({ ...prev, [f.key]: e.target.value }));
                                setPage(0);
                            }}
                        >
                            <option value="">{f.label}</option>
                            {f.options?.map((o) => (
                                <option key={o.value} value={o.value}>{o.label}</option>
                            ))}
                        </select>
                    ))}
                </div>
                <div className="toolbar-right">
                    <span className="record-count">{total} records</span>
                    <button className="btn btn-ghost btn-sm" onClick={fetchData} title="Refresh">
                        <FiRefreshCw size={15} />
                    </button>
                </div>
            </div>

            {/* Table Card */}
            <div className="table-card">
                {loading ? (
                    <div className="table-skeleton">
                        {Array.from({ length: 6 }).map((_, i) => (
                            <div key={i} className="skel-row">
                                {columns.map((_, j) => (
                                    <div key={j} className="skeleton" style={{ height: 14, width: `${60 + Math.random() * 40}%` }} />
                                ))}
                            </div>
                        ))}
                    </div>
                ) : data.length === 0 ? (
                    <div className="empty-state">
                        <div className="empty-state-icon">📋</div>
                        <h3>No {title.toLowerCase()} found</h3>
                        <p>Try adjusting your search or add a new record.</p>
                        <button className="btn btn-primary btn-sm" onClick={openCreate} style={{ marginTop: 16 }}>
                            <FiPlus /> Create First {title.replace(/s$/, '')}
                        </button>
                    </div>
                ) : (
                    <div className="table-scroll">
                        <table className="data-table">
                            <thead>
                                <tr>
                                    {columns.map((col) => (
                                        <th key={col.key}>{col.label}</th>
                                    ))}
                                    <th style={{ width: 90, textAlign: 'center' }}>Actions</th>
                                </tr>
                            </thead>
                            <tbody>
                                {data.map((row, i) => (
                                    <tr key={row.id}>
                                        {columns.map((col) => (
                                            <td key={col.key}>
                                                {col.render ? col.render(row[col.key], row) : (row[col.key] ?? '—')}
                                            </td>
                                        ))}
                                        <td>
                                            <div className="action-buttons">
                                                <button className="action-btn edit" onClick={() => openEdit(row)} title="Edit">
                                                    <FiEdit2 size={14} />
                                                </button>
                                                <button
                                                    className="action-btn delete"
                                                    onClick={() => handleDelete(row.id)}
                                                    title="Delete"
                                                >
                                                    <FiTrash2 size={14} />
                                                </button>
                                            </div>
                                        </td>
                                    </tr>
                                ))}
                            </tbody>
                        </table>
                    </div>
                )}

                {totalPages > 1 && (
                    <div className="pagination">
                        <button disabled={page === 0} onClick={() => setPage(page - 1)}>← Previous</button>
                        <span>Page {page + 1} of {totalPages}</span>
                        <button disabled={page >= totalPages - 1} onClick={() => setPage(page + 1)}>Next →</button>
                    </div>
                )}
            </div>

            {/* Create/Edit Modal */}
            {showModal && (
                <div className="modal-overlay" onClick={() => setShowModal(false)}>
                    <div className="modal" onClick={(e) => e.stopPropagation()}>
                        <div className="modal-header">
                            <h2 className="modal-title">{editing ? 'Edit' : 'New'} {title.replace(/s$/, '')}</h2>
                            <button className="modal-close" onClick={() => setShowModal(false)}>×</button>
                        </div>
                        <form onSubmit={handleSave}>
                            <div className="modal-body">
                                <div className="form-grid">
                                    {formFields.map((field) => (
                                        <div key={field.key} className={`form-group ${field.fullWidth ? 'full-width' : ''}`}>
                                            <label className="form-label">{field.label}</label>
                                            {field.type === 'select' ? (
                                                <select
                                                    className="form-select"
                                                    value={formData[field.key] || ''}
                                                    onChange={(e) => setFormData({ ...formData, [field.key]: e.target.value })}
                                                    required={field.required}
                                                >
                                                    <option value="">Select...</option>
                                                    {field.options?.map((o) => (
                                                        <option key={o.value} value={o.value}>{o.label}</option>
                                                    ))}
                                                </select>
                                            ) : field.type === 'textarea' ? (
                                                <textarea
                                                    className="form-input"
                                                    rows={3}
                                                    value={formData[field.key] || ''}
                                                    onChange={(e) => setFormData({ ...formData, [field.key]: e.target.value })}
                                                    required={field.required}
                                                    placeholder={field.placeholder || ''}
                                                />
                                            ) : (
                                                <input
                                                    className="form-input"
                                                    type={field.type || 'text'}
                                                    value={formData[field.key] || ''}
                                                    onChange={(e) => setFormData({ ...formData, [field.key]: e.target.value })}
                                                    required={field.required}
                                                    placeholder={field.placeholder || ''}
                                                />
                                            )}
                                        </div>
                                    ))}
                                </div>
                            </div>
                            <div className="modal-footer">
                                <button type="button" className="btn btn-secondary" onClick={() => setShowModal(false)}>
                                    Cancel
                                </button>
                                <button type="submit" className="btn btn-primary" disabled={saving}>
                                    {saving ? 'Saving...' : editing ? 'Save Changes' : 'Create'}
                                </button>
                            </div>
                        </form>
                    </div>
                </div>
            )}
        </div>
    );
}
