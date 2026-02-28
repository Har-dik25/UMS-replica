import DataPage from '../../components/DataPage/DataPage';

export default function ProgramsPage() {
    return (
        <DataPage
            title="Programs"
            subtitle="Manage academic programs"
            resource="programs"
            columns={[
                { key: 'id', label: 'ID' },
                { key: 'name', label: 'Program Name' },
                { key: 'department_id', label: 'Department' },
            ]}
            formFields={[
                { key: 'name', label: 'Program Name', required: true },
                { key: 'department_id', label: 'Department ID', type: 'number' },
                { key: 'duration', label: 'Duration' },
            ]}
        />
    );
}
