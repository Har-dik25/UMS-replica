import DataPage from '../../components/DataPage/DataPage';

export default function TimetablePage() {
    return (
        <DataPage
            title="Timetable"
            subtitle="Manage class schedules"
            resource="timetable"
            columns={[
                { key: 'id', label: 'ID' },
                { key: 'subject_id', label: 'Subject' },
                { key: 'faculty_id', label: 'Faculty' },
                { key: 'day', label: 'Day' },
                { key: 'slot_id', label: 'Slot' },
            ]}
            formFields={[
                { key: 'subject_id', label: 'Subject ID', type: 'number', required: true },
                { key: 'faculty_id', label: 'Faculty ID', type: 'number' },
                {
                    key: 'day', label: 'Day', type: 'select', required: true, options: [
                        { value: 'Monday', label: 'Monday' },
                        { value: 'Tuesday', label: 'Tuesday' },
                        { value: 'Wednesday', label: 'Wednesday' },
                        { value: 'Thursday', label: 'Thursday' },
                        { value: 'Friday', label: 'Friday' },
                        { value: 'Saturday', label: 'Saturday' },
                    ]
                },
                { key: 'slot_id', label: 'Slot ID', type: 'number' },
                { key: 'classroom_id', label: 'Classroom ID', type: 'number' },
            ]}
        />
    );
}
