import DataPage from '../../components/DataPage/DataPage';

export default function FinancePage() {
    return (
        <DataPage
            title="Fee Payments"
            subtitle="Manage student fee payments"
            resource="fee-payments"
            columns={[
                { key: 'id', label: 'ID' },
                { key: 'student_id', label: 'Student' },
                { key: 'amount', label: 'Amount' },
                {
                    key: 'status', label: 'Status', render: (v) => (
                        <span className={`badge badge-${v === 'paid' ? 'success' : v === 'pending' ? 'warning' : 'danger'}`}>
                            {v || 'pending'}
                        </span>
                    )
                },
                { key: 'payment_date', label: 'Date' },
            ]}
            formFields={[
                { key: 'student_id', label: 'Student ID', type: 'number', required: true },
                { key: 'amount', label: 'Amount', type: 'number', required: true },
                {
                    key: 'status', label: 'Status', type: 'select', options: [
                        { value: 'paid', label: 'Paid' },
                        { value: 'pending', label: 'Pending' },
                        { value: 'overdue', label: 'Overdue' },
                    ]
                },
                { key: 'payment_date', label: 'Payment Date', type: 'date' },
                { key: 'fee_structure_id', label: 'Fee Structure ID', type: 'number' },
            ]}
        />
    );
}
