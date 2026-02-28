import DataPage from '../../components/DataPage/DataPage';

export default function RolesPage() {
    return (
        <DataPage
            title="Roles & Permissions"
            subtitle="Manage user roles"
            resource="roles"
            columns={[
                { key: 'id', label: 'ID' },
                { key: 'name', label: 'Role Name' },
            ]}
            formFields={[
                { key: 'name', label: 'Role Name', required: true },
                { key: 'description', label: 'Description', type: 'textarea', fullWidth: true },
            ]}
        />
    );
}
