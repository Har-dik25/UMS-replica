import DataPage from '../../components/DataPage/DataPage';

export default function DepartmentsPage() {
    return (
        <DataPage
            title="Departments"
            subtitle="Manage university departments"
            resource="departments"
            columns={[
                { key: 'id', label: 'ID' },
                { key: 'name', label: 'Department Name' },
            ]}
            formFields={[
                { key: 'name', label: 'Department Name', required: true },
            ]}
        />
    );
}
