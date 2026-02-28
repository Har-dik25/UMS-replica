import DataPage from '../../components/DataPage/DataPage';

export default function CoursesPage() {
    return (
        <DataPage
            title="Courses"
            subtitle="Manage courses"
            resource="courses"
            columns={[
                { key: 'id', label: 'ID' },
                { key: 'name', label: 'Course Name' },
                { key: 'code', label: 'Code' },
                { key: 'department_id', label: 'Department' },
            ]}
            formFields={[
                { key: 'name', label: 'Course Name', required: true },
                { key: 'code', label: 'Course Code', required: true },
                { key: 'department_id', label: 'Department ID', type: 'number' },
                { key: 'credits', label: 'Credits', type: 'number' },
            ]}
        />
    );
}
