# 🎮 QuestBoard - Gamified Task Manager

🌐 Languages:
- 🇺🇸 English
- 🇮🇷 فارسی: [README_FA.md](README_FA.md)

A gamified task management application that transforms your daily tasks into an adventure.

Complete tasks, earn XP, level up, unlock achievements, maintain daily streaks, and track your productivity like a video game.

---

## ✨ Features

### 🔐 Authentication

* User registration and login
* JWT-based authentication
* Profile management
* Password management

### 📋 Task Management

* Create, update, and delete tasks
* Task priorities
* Due dates
* Task filtering

### 📝 Subtasks & Progress

* Break tasks into smaller steps
* Track completion progress visually

### ⚡ XP & Level System

* Earn XP by completing tasks
* Level up your account

### 🏆 Achievements

* Unlock unique achievements and medals

### 🔥 Daily Streaks

* Track your daily consistency
* Build productive habits

### 📊 Statistics

* View task history
* Track personal productivity

### 🖼️ Avatar Upload

* Upload a custom profile picture

### 🎨 Gaming UI

* Dark gaming theme
* Responsive design

---

# 🛠️ Tech Stack

| Layer          | Technology                    |
| -------------- | ----------------------------- |
| Backend        | Python 3.11 + FastAPI         |
| Database       | PostgreSQL                    |
| ORM            | SQLAlchemy                    |
| Authentication | JWT + bcrypt                  |
| Frontend       | HTML, CSS, Vanilla JavaScript |
| API Docs       | Swagger UI                    |

---

# 📂 Project Structure

```text
questboard/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── database.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   ├── utils.py
│   │   ├── services.py
│   │   ├── seed.py
│   │   │
│   │   └── routers/
│   │       ├── auth.py
│   │       ├── tasks.py
│   │       └── profile.py
│   │
│   ├── requirements.txt
│   └── .env
│
└── frontend/
    ├── index.html
    │
    ├── assets/
    │   ├── css/
    │   ├── js/
    │   └── images/
    │
    └── pages/
        ├── login.html
        ├── register.html
        ├── dashboard.html
        ├── tasks.html
        ├── profile.html
        ├── achievements.html
        ├── history.html
        └── settings.html
```

---

# 🚀 Getting Started

## Requirements

* Python 3.10+
* PostgreSQL
* pip

---

## Backend Setup

Clone repository:

```bash
git clone https://github.com/Mpyj/questboard.git

cd questboard/backend
```

Create virtual environment:

```bash
python -m venv venv
```

Activate:

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create `.env` file:

```env
DATABASE_URL=postgresql://postgres:password@localhost:5432/task_manager_db

SECRET_KEY=your-secret-key

ALGORITHM=HS256

ACCESS_TOKEN_EXPIRE_MINUTES=30
```

---

## Database Setup

```bash
psql -U postgres -c "CREATE DATABASE task_manager_db;"
```

---

## Run Server

```bash
uvicorn app.main:app --reload --port 8000
```

API Documentation:

```
http://127.0.0.1:8000/docs
```

---

# 📡 API Endpoints

## Authentication

| Method | Endpoint                | Auth |
| ------ | ----------------------- | ---- |
| POST   | `/auth/register`        | ❌    |
| POST   | `/auth/login`           | ❌    |
| GET    | `/auth/me`              | ✅    |
| PUT    | `/auth/update-profile`  | ✅    |
| PUT    | `/auth/change-password` | ✅    |
| POST   | `/auth/upload-avatar`   | ✅    |

---

## Tasks

| Method | Endpoint           | Auth |
| ------ | ------------------ | ---- |
| GET    | `/tasks/`          | ✅    |
| POST   | `/tasks/`          | ✅    |
| PUT    | `/tasks/{id}`      | ✅    |
| PUT    | `/tasks/{id}/done` | ✅    |
| DELETE | `/tasks/{id}`      | ✅    |

---

## Achievements

| Icon | Achievement           | XP  |
| ---- | --------------------- | --- |
| ✅    | First completed task  | 50  |
| 📅   | 7-day streak          | 100 |
| 🔥   | 30-day streak         | 500 |
| ⭐    | Complete 100 tasks    | 300 |
| 🛡️  | Reach level 10        | 200 |
| ⚡    | Complete 5 hard tasks | 150 |

---

# 📸 Screenshots

Place screenshots inside:

```text
screenshots/
```

Example:

```text
screenshots/
├── landing.png
├── dashboard.png
├── tasks.png
├── achievements.png
└── profile.png
```

---

# 🗺️ Roadmap

## Completed

* ✅ Authentication
* ✅ Task Management
* ✅ Subtasks
* ✅ XP System
* ✅ Level System
* ✅ Achievements
* ✅ Daily Streaks
* ✅ Avatar Upload

## Future Plans

* ⬜ Google/GitHub OAuth
* ⬜ Leaderboard
* ⬜ PWA Support

---

# 👤 Author

**Mohamad Parsa**

GitHub:
https://github.com/Mpyj

---

# 📝 License

MIT License

---

⭐ If you like this project, consider giving it a star!
