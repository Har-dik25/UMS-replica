import DataPage from '../../components/DataPage/DataPage';

const columns = [
    { key: 'id', label: 'ID' },
    { key: 'first_name', label: 'First Name' },
    { key: 'last_name', label: 'Last Name' },
    { key: 'email', label: 'Email' },
    { key: 'department_id', label: 'Department' },
];

const formFields = [
    { key: 'first_name', label: 'First Name', required: true },
    { key: 'last_name', label: 'Last Name', required: true },
    { key: 'email', label: 'Email', type: 'email', required: true },
    { key: 'phone', label: 'Phone' },
    { key: 'department_id', label: 'Department ID', type: 'number' },
    { key: 'designation_id', label: 'Designation ID', type: 'number' },
];

export default function FacultyPage() {
    return (
        <DataPage
            title="Faculty"
            subtitle="Manage faculty members"
            resource="faculty"
            columns={columns}
            formFields={formFields}
        />
    );
}
