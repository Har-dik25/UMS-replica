import DataPage from '../../components/DataPage/DataPage';

export default function AttendancePage() {
    return (
        <DataPage
            title="Attendance"
            subtitle="Track student attendance"
            resource="attendance"
            columns={[
                { key: 'id', label: 'ID' },
                { key: 'student_id', label: 'Student' },
                { key: 'subject_id', label: 'Subject' },
                { key: 'date', label: 'Date' },
                {
                    key: 'status', label: 'Status', render: (v) => (
                        <span className={`badge badge-${v === 'present' ? 'success' : v === 'absent' ? 'danger' : 'warning'}`}>
                            {v}
                        </span>
                    )
                },
            ]}
            formFields={[
                { key: 'student_id', label: 'Student ID', type: 'number', required: true },
                { key: 'subject_id', label: 'Subject ID', type: 'number', required: true },
                { key: 'date', label: 'Date', type: 'date', required: true },
                {
                    key: 'status', label: 'Status', type: 'select', required: true, options: [
                        { value: 'present', label: 'Present' },
                        { value: 'absent', label: 'Absent' },
                        { value: 'late', label: 'Late' },
                        { value: 'excused', label: 'Excused' },
                    ]
                },
            ]}
        />
    );
}
