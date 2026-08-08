# 🎮 QuestBoard - Gamified Task Manager

<p align="center">
  A gamified task management application that transforms your daily tasks into an adventure.
</p>

Complete tasks, earn XP, level up, unlock achievements, maintain daily streaks, and track your productivity like a video game.

---

## 🌐 Language

* 🇺🇸 English
* 🇮🇷 فارسی: [README_FA.md](README_FA.md)

---

# ✨ Features

## 🔐 Authentication

* User registration and login
* JWT-based authentication
* Profile management
* Password management

## 📋 Task Management

* Create, update, and delete tasks
* Set task priorities
* Add due dates
* Filter tasks

## 📝 Subtasks & Progress Tracking

* Break large tasks into smaller steps
* Track completion progress visually

## ⚡ XP & Level System

* Earn XP by completing tasks
* Level up your account
* Progress through different levels

## 🏆 Achievement System

* Unlock unique achievements
* Collect achievement medals

## 🔥 Daily Streak System

* Track daily activity
* Build productive habits

## 📊 Statistics

* View task history
* Track personal productivity

## 🖼️ Avatar Upload

* Upload a custom profile picture

## 🎨 Gaming UI

* Dark gaming theme
* Responsive interface

---

# 🛠️ Tech Stack

| Layer             | Technology                    |
| ----------------- | ----------------------------- |
| Backend           | Python 3.11 + FastAPI         |
| Database          | PostgreSQL                    |
| ORM               | SQLAlchemy                    |
| Authentication    | JWT + bcrypt                  |
| Frontend          | HTML, CSS, Vanilla JavaScript |
| API Documentation | Swagger UI                    |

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

Before running the project, make sure you have:

* Python 3.10+
* PostgreSQL
* pip

---

# ⚙️ Backend Setup

Clone the repository:

```bash
git clone https://github.com/Mpyj/questboard.git

cd questboard/backend
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment:

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file inside the backend folder:

```env
DATABASE_URL=postgresql://postgres:password@localhost:5432/task_manager_db

SECRET_KEY=your-secret-key

ALGORITHM=HS256

ACCESS_TOKEN_EXPIRE_MINUTES=30
```

---

# 🗄️ Database Setup

Create the database:

```bash
psql -U postgres -c "CREATE DATABASE task_manager_db;"
```

---

# ▶️ Run Backend

Start the FastAPI server:

```bash
uvicorn app.main:app --reload --port 8000
```

API documentation:

```
http://127.0.0.1:8000/docs
```

---

# 🌐 Frontend Setup

Open:

```
frontend/index.html
```

directly in your browser.

You can also use VS Code Live Server.

---

# 📡 API Endpoints

## Authentication

| Method | Endpoint                | Authentication |
| ------ | ----------------------- | -------------- |
| POST   | `/auth/register`        | ❌              |
| POST   | `/auth/login`           | ❌              |
| GET    | `/auth/me`              | ✅              |
| PUT    | `/auth/update-profile`  | ✅              |
| PUT    | `/auth/change-password` | ✅              |
| POST   | `/auth/upload-avatar`   | ✅              |

---

## Tasks

| Method | Endpoint           | Authentication |
| ------ | ------------------ | -------------- |
| GET    | `/tasks/`          | ✅              |
| POST   | `/tasks/`          | ✅              |
| PUT    | `/tasks/{id}`      | ✅              |
| PUT    | `/tasks/{id}/done` | ✅              |
| DELETE | `/tasks/{id}`      | ✅              |

---

## Subtasks

| Method | Endpoint                      | Authentication |
| ------ | ----------------------------- | -------------- |
| POST   | `/tasks/{id}/subtasks`        | ✅              |
| PUT    | `/tasks/subtasks/{id}/toggle` | ✅              |
| DELETE | `/tasks/subtasks/{id}`        | ✅              |

---

## Profile

| Method | Endpoint                | Authentication |
| ------ | ----------------------- | -------------- |
| GET    | `/profile/stats`        | ✅              |
| GET    | `/profile/achievements` | ✅              |
| GET    | `/profile/history`      | ✅              |

---

# 🏆 Achievements

| Icon | Achievement              | XP     |
| ---- | ------------------------ | ------ |
| ✅    | Complete your first task | 50 XP  |
| 📅   | Maintain a 7-day streak  | 100 XP |
| 🔥   | Maintain a 30-day streak | 500 XP |
| ⭐    | Complete 100 tasks       | 300 XP |
| 🛡️  | Reach level 10           | 200 XP |
| ⚡    | Complete 5 hard tasks    | 150 XP |

---

# 📸 Screenshots

Here are some screenshots from QuestBoard:

## Landing Page

![Landing Page](screenshots/landing.png)

## Dashboard

![Dashboard](screenshots/dashboard.png)

## Tasks

![Tasks](screenshots/tasks.png)

## Achievements

![Achievements](screenshots/achievements.png)

## Profile

![Profile](screenshots/profile.png)

---

# 🗺️ Roadmap

## Completed

* ✅ User Authentication
* ✅ Task CRUD
* ✅ Subtasks
* ✅ XP System
* ✅ Level System
* ✅ Achievements
* ✅ Daily Streaks
* ✅ Avatar Upload

## Future Improvements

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

This project is licensed under the MIT License.

---

⭐ If you like this project, consider giving it a star!
