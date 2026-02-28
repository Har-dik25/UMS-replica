import DataPage from '../../components/DataPage/DataPage';

export default function HostelsPage() {
    return (
        <DataPage
            title="Hostels"
            subtitle="Manage hostel facilities"
            resource="hostels"
            columns={[
                { key: 'id', label: 'ID' },
                { key: 'name', label: 'Hostel Name' },
            ]}
            formFields={[
                { key: 'name', label: 'Hostel Name', required: true },
                { key: 'capacity', label: 'Capacity', type: 'number' },
            ]}
        />
    );
}
