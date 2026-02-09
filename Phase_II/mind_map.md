Todo Full-Stack Application
│
├── 📌 Core Goal
│   ├── Convert CLI Todo App → Web App
│   ├── Multi-user support
│   ├── Persistent storage (Neon PostgreSQL)
│   └── Spec-driven development (Gemini CLI + Spec-Kit Plus)
│
├── 🎨 Frontend (Next.js 16+ | App Router)
│   ├── App Router Structure
│   │   ├── /app
│   │   │   ├── layout.tsx
│   │   │   ├── page.tsx (Landing)
│   │   │   ├── /auth
│   │   │   │   ├── login/page.tsx
│   │   │   │   └── signup/page.tsx
│   │   │   ├── /dashboard
│   │   │   │   ├── page.tsx
│   │   │   │   └── loading.tsx
│   │
│   ├── Components
│   │   ├── Navbar.tsx
│   │   ├── TaskCard.tsx
│   │   ├── TaskForm.tsx
│   │   ├── TaskList.tsx
│   │   └── Button / Modal / Input
│   │
│   ├── State & API
│   │   ├── fetch / axios
│   │   ├── server actions
│   │   └── auth session handling
│   │
│   └── Styling
│       ├── Tailwind CSS
│       └── Responsive UI (Mobile + Desktop)
│
├── ⚙️ Backend (FastAPI)
│   ├── app/
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── database.py
│   │   │
│   │   ├── models/
│   │   │   ├── user.py
│   │   │   └── task.py
│   │   │
│   │   ├── schemas/
│   │   │   ├── user.py
│   │   │   └── task.py
│   │   │
│   │   ├── routers/
│   │   │   ├── auth.py
│   │   │   └── tasks.py
│   │   │
│   │   ├── services/
│   │   │   ├── auth_service.py
│   │   │   └── task_service.py
│   │   │
│   │   └── dependencies/
│   │       └── auth.py
│
├── 🔐 Authentication (Better Auth)
│   ├── Signup
│   ├── Login
│   ├── JWT / Session Tokens
│   ├── User-based task isolation
│   └── Secure API access
│
├── 🗄️ Database (Neon Serverless PostgreSQL)
│   ├── Tables
│   │   ├── users
│   │   │   ├── id
│   │   │   ├── email
│   │   │   ├── password_hash
│   │   │   └── created_at
│   │   │
│   │   └── tasks
│   │       ├── id
│   │       ├── user_id (FK)
│   │       ├── title
│   │       ├── description
│   │       ├── completed
│   │       └── created_at
│   │
│   └── ORM
│       └── SQLModel
│
├── 🔁 REST API Endpoints
│   ├── GET    /api/{user_id}/tasks
│   ├── POST   /api/{user_id}/tasks
│   ├── GET    /api/{user_id}/tasks/{id}
│   ├── PUT    /api/{user_id}/tasks/{id}
│   ├── DELETE /api/{user_id}/tasks/{id}
│   └── PATCH  /api/{user_id}/tasks/{id}/complete
│
├── 📜 Spec-Driven Development
│   ├── Requirements → Specs
│   ├── Specs → API contracts
│   ├── Specs → DB schema
│   └── Specs → UI behavior
│
└── 🚀 Deployment
    ├── Backend → Railway / Fly.io / Render
    ├── Frontend → Vercel
    ├── Database → Neon.tech
    └── ENV Management (.env)
