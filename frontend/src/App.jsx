import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import { AuthProvider, useAuth } from './context/AuthContext';
import { ToastProvider } from './context/ToastContext';

import Layout from './components/Layout/Layout';
import Login from './pages/Login/Login';
import Dashboard from './pages/Dashboard/Dashboard';
import StudentsPage from './pages/Students/StudentsPage';
import FacultyPage from './pages/Faculty/FacultyPage';
import StaffPage from './pages/Staff/StaffPage';
import GuardiansPage from './pages/Guardians/GuardiansPage';
import DepartmentsPage from './pages/Departments/DepartmentsPage';
import ProgramsPage from './pages/Programs/ProgramsPage';
import CoursesPage from './pages/Courses/CoursesPage';
import SubjectsPage from './pages/Subjects/SubjectsPage';
import EnrollmentsPage from './pages/Enrollments/EnrollmentsPage';
import AttendancePage from './pages/Attendance/AttendancePage';
import TimetablePage from './pages/Timetable/TimetablePage';
import ExamsPage from './pages/Exams/ExamsPage';
import ResultsPage from './pages/Results/ResultsPage';
import FinancePage from './pages/Finance/FinancePage';
import LibraryPage from './pages/Library/LibraryPage';
import HostelsPage from './pages/Hostels/HostelsPage';
import RolesPage from './pages/Roles/RolesPage';

function ProtectedRoute({ children }) {
  const { isAuthenticated } = useAuth();
  if (!isAuthenticated) return <Navigate to="/login" replace />;
  return children;
}

function AppRoutes() {
  const { isAuthenticated } = useAuth();

  return (
    <Routes>
      <Route
        path="/login"
        element={isAuthenticated ? <Navigate to="/" replace /> : <Login />}
      />
      <Route
        path="/"
        element={
          <ProtectedRoute>
            <Layout />
          </ProtectedRoute>
        }
      >
        <Route index element={<Dashboard />} />
        <Route path="students" element={<StudentsPage />} />
        <Route path="faculty" element={<FacultyPage />} />
        <Route path="staff" element={<StaffPage />} />
        <Route path="guardians" element={<GuardiansPage />} />
        <Route path="departments" element={<DepartmentsPage />} />
        <Route path="programs" element={<ProgramsPage />} />
        <Route path="courses" element={<CoursesPage />} />
        <Route path="subjects" element={<SubjectsPage />} />
        <Route path="enrollments" element={<EnrollmentsPage />} />
        <Route path="attendance" element={<AttendancePage />} />
        <Route path="timetable" element={<TimetablePage />} />
        <Route path="exams" element={<ExamsPage />} />
        <Route path="results" element={<ResultsPage />} />
        <Route path="finance" element={<FinancePage />} />
        <Route path="library" element={<LibraryPage />} />
        <Route path="hostels" element={<HostelsPage />} />
        <Route path="roles" element={<RolesPage />} />
      </Route>
      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  );
}

export default function App() {
  return (
    <BrowserRouter>
      <AuthProvider>
        <ToastProvider>
          <AppRoutes />
        </ToastProvider>
      </AuthProvider>
    </BrowserRouter>
  );
}
