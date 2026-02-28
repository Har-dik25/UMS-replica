# CampusFlow — University Management System

A full-stack University Management System built with **FastAPI** (Python) and **React** (Vite).

## Features

- 🎓 **Student Management** — Records, profiles, and enrollment tracking
- 👨‍🏫 **Faculty & Staff** — Profiles, designations, and departments
- 📚 **Academics** — Departments, programs, courses, subjects, enrollments
- 📅 **Attendance & Timetable** — Daily tracking and schedule management
- 📝 **Exams & Results** — Exam scheduling, centers, and grade management
- 💰 **Finance** — Fee payments, scholarships, and refunds
- 📖 **Library** — Book catalog, issues, returns, and categories
- 🏠 **Hostels** — Room allocation and hostel management
- 🔐 **Authentication** — JWT-based login/register with role-based access

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | React 19, Vite, React Router, React Icons |
| Backend | FastAPI, Uvicorn, Python 3.13 |
| Database | Supabase (PostgreSQL) |
| Auth | JWT (local SQLite for users) |

## Getting Started

### Prerequisites
- Node.js 18+
- Python 3.10+

### Backend Setup
```bash
cd backend
pip install -r requirements.txt
python -m uvicorn main:app --reload --port 8000
```

### Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

The frontend runs on `http://localhost:5173` and the backend on `http://localhost:8000`.

## Project Structure

```
UMS/
├── backend/
│   ├── main.py                 # FastAPI app entry point
│   ├── database.py             # Supabase connection
│   ├── auth.py                 # JWT authentication
│   ├── local_db.py             # Local SQLite for user auth
│   ├── routers/                # API route handlers
│   │   ├── auth_router.py
│   │   ├── student_router.py
│   │   ├── faculty_router.py
│   │   └── ... (13 routers)
│   └── schemas/                # Pydantic models
├── frontend/
│   ├── src/
│   │   ├── components/         # Reusable UI components
│   │   │   ├── Header/         # Top navigation bar
│   │   │   ├── Layout/         # App layout wrapper
│   │   │   └── DataPage/       # Generic CRUD page
│   │   ├── pages/              # Route pages (18 pages)
│   │   ├── context/            # Auth & Toast contexts
│   │   └── services/           # API client
│   └── index.html
└── README.md
```

## API Endpoints

The backend exposes **109 API endpoints** covering:
- Authentication (register, login, profile)
- CRUD operations for all 50+ database tables
- Dashboard statistics
- Search and pagination support

## License

MIT
