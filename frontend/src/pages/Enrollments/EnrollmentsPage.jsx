import DataPage from '../../components/DataPage/DataPage';

export default function EnrollmentsPage() {
    return (
        <DataPage
            title="Enrollments"
            subtitle="Manage student enrollments"
            resource="enrollments"
            columns={[
                { key: 'id', label: 'ID' },
                { key: 'student_id', label: 'Student' },
                { key: 'course_id', label: 'Course' },
                { key: 'semester_id', label: 'Semester' },
                {
                    key: 'status', label: 'Status', render: (v) => (
                        <span className={`badge badge-${v === 'enrolled' ? 'success' : v === 'dropped' ? 'danger' : 'info'}`}>
                            {v || 'enrolled'}
                        </span>
                    )
                },
            ]}
            formFields={[
                { key: 'student_id', label: 'Student ID', type: 'number', required: true },
                { key: 'course_id', label: 'Course ID', type: 'number', required: true },
                { key: 'semester_id', label: 'Semester ID', type: 'number' },
                { key: 'academic_year_id', label: 'Academic Year ID', type: 'number' },
                {
                    key: 'status', label: 'Status', type: 'select', options: [
                        { value: 'enrolled', label: 'Enrolled' },
                        { value: 'completed', label: 'Completed' },
                        { value: 'dropped', label: 'Dropped' },
                    ]
                },
            ]}
        />
    );
}
