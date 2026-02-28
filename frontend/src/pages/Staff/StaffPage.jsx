import DataPage from '../../components/DataPage/DataPage';

const columns = [
    { key: 'id', label: 'ID' },
    { key: 'name', label: 'Name' },
    { key: 'email', label: 'Email' },
];

const formFields = [
    { key: 'name', label: 'Name', required: true },
    { key: 'email', label: 'Email', type: 'email' },
    { key: 'phone', label: 'Phone' },
];

export default function StaffPage() {
    return (
        <DataPage
            title="Staff"
            subtitle="Manage non-teaching staff"
            resource="staff"
            columns={columns}
            formFields={formFields}
        />
    );
}
