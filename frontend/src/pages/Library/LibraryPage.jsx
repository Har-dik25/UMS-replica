import DataPage from '../../components/DataPage/DataPage';

export default function LibraryPage() {
    return (
        <DataPage
            title="Library Books"
            subtitle="Manage library catalog"
            resource="books"
            columns={[
                { key: 'id', label: 'ID' },
                { key: 'title', label: 'Title' },
                { key: 'isbn', label: 'ISBN' },
            ]}
            formFields={[
                { key: 'title', label: 'Book Title', required: true },
                { key: 'isbn', label: 'ISBN' },
                { key: 'category_id', label: 'Category ID', type: 'number' },
            ]}
        />
    );
}
