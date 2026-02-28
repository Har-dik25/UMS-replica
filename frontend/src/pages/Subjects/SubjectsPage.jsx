import DataPage from '../../components/DataPage/DataPage';

export default function SubjectsPage() {
    return (
        <DataPage
            title="Subjects"
            subtitle="Manage subjects within courses"
            resource="subjects"
            columns={[
                { key: 'id', label: 'ID' },
                { key: 'name', label: 'Subject Name' },
                { key: 'code', label: 'Code' },
                { key: 'credits', label: 'Credits' },
                { key: 'course_id', label: 'Course' },
                { key: 'semester_id', label: 'Semester' },
            ]}
            formFields={[
                { key: 'name', label: 'Subject Name', required: true },
                { key: 'code', label: 'Subject Code', required: true },
                { key: 'credits', label: 'Credits', type: 'number' },
                { key: 'course_id', label: 'Course ID', type: 'number' },
                { key: 'semester_id', label: 'Semester ID', type: 'number' },
                { key: 'description', label: 'Description', type: 'textarea', fullWidth: true },
            ]}
        />
    );
}
