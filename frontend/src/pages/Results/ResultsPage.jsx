import DataPage from '../../components/DataPage/DataPage';

export default function ResultsPage() {
    return (
        <DataPage
            title="Results"
            subtitle="Manage exam results"
            resource="results"
            columns={[
                { key: 'id', label: 'ID' },
                { key: 'student_id', label: 'Student' },
                { key: 'exam_id', label: 'Exam' },
                { key: 'subject_id', label: 'Subject' },
                { key: 'marks', label: 'Marks' },
                { key: 'grade', label: 'Grade' },
            ]}
            formFields={[
                { key: 'student_id', label: 'Student ID', type: 'number', required: true },
                { key: 'exam_id', label: 'Exam ID', type: 'number', required: true },
                { key: 'subject_id', label: 'Subject ID', type: 'number', required: true },
                { key: 'marks', label: 'Marks', type: 'number' },
                { key: 'grade', label: 'Grade' },
                { key: 'semester_id', label: 'Semester ID', type: 'number' },
            ]}
        />
    );
}
