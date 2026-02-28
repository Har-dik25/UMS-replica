import DataPage from '../../components/DataPage/DataPage';

export default function GuardiansPage() {
    return (
        <DataPage
            title="Guardians"
            subtitle="Manage student guardians"
            resource="guardians"
            columns={[
                { key: 'id', label: 'ID' },
                { key: 'name', label: 'Name' },
                { key: 'phone', label: 'Phone' },
                { key: 'relationship', label: 'Relationship' },
                { key: 'student_id', label: 'Student ID' },
            ]}
            formFields={[
                { key: 'name', label: 'Name', required: true },
                { key: 'phone', label: 'Phone', required: true },
                { key: 'email', label: 'Email', type: 'email' },
                { key: 'relationship', label: 'Relationship' },
                { key: 'student_id', label: 'Student ID', type: 'number', required: true },
            ]}
        />
    );
}
