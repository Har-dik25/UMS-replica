import DataPage from '../../components/DataPage/DataPage';

export default function ExamsPage() {
    return (
        <DataPage
            title="Exams"
            subtitle="Manage examinations"
            resource="exams"
            columns={[
                { key: 'id', label: 'ID' },
                { key: 'name', label: 'Exam Name' },
                { key: 'semester_id', label: 'Semester' },
                { key: 'academic_year_id', label: 'Academic Year' },
            ]}
            formFields={[
                { key: 'name', label: 'Exam Name', required: true },
                { key: 'type', label: 'Type' },
                { key: 'semester_id', label: 'Semester ID', type: 'number' },
                { key: 'academic_year_id', label: 'Academic Year ID', type: 'number' },
            ]}
        />
    );
}
