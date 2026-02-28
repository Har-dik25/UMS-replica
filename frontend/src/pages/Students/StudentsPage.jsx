import DataPage from '../../components/DataPage/DataPage';

const columns = [
    { key: 'id', label: 'ID' },
    { key: 'first_name', label: 'First Name' },
    { key: 'last_name', label: 'Last Name' },
    { key: 'email', label: 'Email' },
    { key: 'phone', label: 'Phone' },
    { key: 'enrollment_number', label: 'Enrollment #' },
    {
        key: 'status', label: 'Status', render: (v) => (
            <span className={`badge badge-${v === 'active' ? 'success' : v === 'inactive' ? 'danger' : 'warning'}`}>
                {v || 'active'}
            </span>
        )
    },
];

const formFields = [
    { key: 'first_name', label: 'First Name', required: true },
    { key: 'last_name', label: 'Last Name', required: true },
    { key: 'email', label: 'Email', type: 'email', required: true },
    { key: 'phone', label: 'Phone' },
    { key: 'enrollment_number', label: 'Enrollment Number' },
    { key: 'date_of_birth', label: 'Date of Birth', type: 'date' },
    {
        key: 'gender', label: 'Gender', type: 'select', options: [
            { value: 'male', label: 'Male' },
            { value: 'female', label: 'Female' },
            { value: 'other', label: 'Other' },
        ]
    },
    {
        key: 'status', label: 'Status', type: 'select', options: [
            { value: 'active', label: 'Active' },
            { value: 'inactive', label: 'Inactive' },
            { value: 'graduated', label: 'Graduated' },
            { value: 'suspended', label: 'Suspended' },
        ]
    },
    { key: 'department_id', label: 'Department ID', type: 'number' },
    { key: 'program_id', label: 'Program ID', type: 'number' },
];

export default function StudentsPage() {
    return (
        <DataPage
            title="Students"
            subtitle="Manage student records"
            resource="students"
            columns={columns}
            formFields={formFields}
        />
    );
}
