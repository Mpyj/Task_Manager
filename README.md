<a name="readme-top"></a>

<!-- PROJECT LOGO -->
<br />
<div align="center">
  <img src="frontend/assets/images/photo_6010576770073038349_y.jpg" alt="QuestBoard Banner" style="border-radius: 12px; max-width: 800px; width: 100%;">
  
  <h1 align="center">🎮 QuestBoard</h1>
  
  <p align="center">
    A gamified task management application that turns your daily to-do list into an epic adventure!
    <br />
    <a href="https://github.com/Mpyj/questboard"><strong>Explore the docs »</strong></a>
    <br />
    <br />
    <a href="#-screenshots">View Screenshots</a>
    ·
    <a href="https://github.com/Mpyj/questboard/issues">Report Bug</a>
    ·
    <a href="https://github.com/Mpyj/questboard/issues">Request Feature</a>
  </p>
</div>

<!-- TABLE OF CONTENTS -->
<details>
  <summary>📑 Table of Contents</summary>
  <ol>
    <li><a href="#-about-the-project">About The Project</a></li>
    <li><a href="#-features">Features</a></li>
    <li><a href="#-tech-stack">Tech Stack</a></li>
    <li><a href="#-project-structure">Project Structure</a></li>
    <li><a href="#-getting-started">Getting Started</a>
      <ul>
        <li><a href="#prerequisites">Prerequisites</a></li>
        <li><a href="#backend-setup">Backend Setup</a></li>
        <li><a href="#frontend-setup">Frontend Setup</a></li>
      </ul>
    </li>
    <li><a href="#-api-endpoints">API Endpoints</a></li>
    <li><a href="#-achievements">Achievements</a></li>
    <li><a href="#-screenshots">Screenshots</a></li>
    <li><a href="#-roadmap">Roadmap</a></li>
    <li><a href="#-contributing">Contributing</a></li>
    <li><a href="#-license">License</a></li>
    <li><a href="#-contact">Contact</a></li>
    <li><a href="#-acknowledgments">Acknowledgments</a></li>
  </ol>
</details>

---

## 📖 About The Project

QuestBoard is a full-stack task management application with a **gamification system** that makes productivity fun and engaging. Instead of boring to-do lists, users earn **XP points**, **level up**, unlock **achievements**, and build **daily streaks** – just like in a video game.

### Why QuestBoard?

- 🎮 **Gamified Experience**: Every task gives XP. Level up and feel the progress.
- 📊 **Track Progress**: Subtasks with visual progress bars for each task.
- 🏆 **Stay Motivated**: Unlock 6 unique achievements as you go.
- 🔥 **Build Habits**: Daily streak system encourages consistency.

---

## ✨ Features

| Category | Features |
|----------|----------|
| 🔐 **Authentication** | Register, Login, JWT tokens, Password change, Profile update |
| 📋 **Tasks** | CRUD operations, Priority levels (High/Medium/Low), Due dates, Filters |
| 📝 **Subtasks** | Break tasks into steps, Toggle completion, Visual progress bar |
| ⚡ **Gamification** | XP earning, Level-up system, Coins, Streak days |
| 🏆 **Achievements** | 6 unlockable medals with conditions and XP rewards |
| 📊 **Analytics** | Task history, Weekly stats, Completion rates |
| 🖼️ **Profile** | Avatar upload, Personal stats dashboard |
| 🎨 **UI/UX** | Dark gaming theme, Responsive design, Smooth animations |

---

## 🛠️ Tech Stack

| Layer | Technology | Version |
|-------|------------|---------|
| **Backend Framework** | FastAPI | 0.109+ |
| **Database** | PostgreSQL | 14+ |
| **ORM** | SQLAlchemy | 2.0+ |
| **Authentication** | JWT (python-jose) + bcrypt | - |
| **Validation** | Pydantic v2 | 2.5+ |
| **Frontend** | Vanilla HTML/CSS/JS | - |
| **API Documentation** | Swagger UI (OpenAPI) | Auto-generated |

---

## 📂 Project Structure
questboard/
├── backend/ # FastAPI Backend
│ ├── app/
│ │ ├── init.py
│ │ ├── main.py # Application entry point
│ │ ├── database.py # PostgreSQL connection & session
│ │ ├── models.py # SQLAlchemy models (User, Task, SubTask, Achievement)
│ │ ├── schemas.py # Pydantic validation schemas
│ │ ├── utils.py # JWT handling & password hashing
│ │ ├── services.py # XP system & achievement logic
│ │ ├── seed.py # Initial data seeder
│ │ └── routers/
│ │ ├── init.py
│ │ ├── auth.py # Authentication endpoints
│ │ ├── tasks.py # Task & SubTask CRUD endpoints
│ │ └── profile.py # Profile, stats & achievements endpoints
│ ├── uploads/avatars/ # Uploaded profile pictures
│ ├── requirements.txt # Python dependencies
│ └── .env # Environment variables (git-ignored)
│
└── frontend/ # Static Frontend
├── index.html # Landing page
├── assets/
│ ├── css/
│ │ └── style.css # Global dark theme stylesheet
│ ├── js/
│ │ ├── api.js # API communication layer
│ │ ├── auth.js # Authentication logic
│ │ ├── dashboard.js # Dashboard data loading
│ │ └── tasks.js # Tasks & subtasks management
│ └── images/ # Static images
└── pages/
├── login.html # Login page
├── register.html # Registration page
├── dashboard.html # User dashboard
├── tasks.html # Task management with subtasks
├── profile.html # User profile & statistics
├── achievements.html # Achievement gallery
├── history.html # Completed tasks history
└── settings.html # Settings & avatar upload

text

---

## 🚀 Getting Started

### Prerequisites

- **Python** 3.10 or higher
- **PostgreSQL** 14 or higher
- **pip** (Python package manager)
- **Git** (for cloning)

### Backend Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Mpyj/questboard.git
   cd questboard/backend
Create and activate virtual environment:

bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
Install dependencies:

bash
pip install -r requirements.txt
Configure environment variables:

Create a .env file in the backend/ directory:

env
DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@localhost:5432/task_manager_db
SECRET_KEY=your-super-secret-key-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
Create the database:

bash
psql -U postgres -c "CREATE DATABASE task_manager_db;"
Run database migrations & seed data:

bash
# Tables are auto-created on startup
uvicorn app.main:app --reload --port 8000

# In a new terminal, seed initial data:
python -m app.seed
Access the API:

API Base URL: http://127.0.0.1:8000

Interactive Docs: http://127.0.0.1:8000/docs

Health Check: http://127.0.0.1:8000/health

Frontend Setup
Open frontend/index.html directly in your browser

OR

Use Live Server extension in VS Code:

Open the frontend/ folder in VS Code

Right-click index.html → "Open with Live Server"

📡 API Endpoints
🔐 Authentication
Method	Endpoint	Auth	Description
POST	/auth/register	❌	Register new user
POST	/auth/login	❌	Login & get JWT token
GET	/auth/me	✅	Get current user profile
PUT	/auth/update-profile	✅	Update username/email/name
PUT	/auth/change-password	✅	Change password
POST	/auth/upload-avatar	✅	Upload profile picture
📋 Tasks
Method	Endpoint	Auth	Description
GET	/tasks/	✅	List tasks (filters: status, priority, date)
POST	/tasks/	✅	Create new task
GET	/tasks/{id}	✅	Get task with subtasks
PUT	/tasks/{id}	✅	Update task
PUT	/tasks/{id}/done	✅	Complete task (+XP reward)
DELETE	/tasks/{id}	✅	Delete task
📝 SubTasks
Method	Endpoint	Auth	Description
POST	/tasks/{id}/subtasks	✅	Add subtask to task
PUT	/tasks/subtasks/{id}/toggle	✅	Toggle subtask done/undone
DELETE	/tasks/subtasks/{id}	✅	Delete subtask
📊 Profile & Analytics
Method	Endpoint	Auth	Description
GET	/profile/stats	✅	User statistics
GET	/profile/achievements	✅	All achievements with unlock status
GET	/profile/history	✅	Completed tasks history (by month/year)
✅ = Requires JWT token in Authorization: Bearer <token> header

🏆 Achievements
#	Icon	Name	Description	XP Reward	Condition
1	✅	First Task	Complete your very first task	50 XP	1 task done
2	📅	7-Day Streak	Stay active for a full week	100 XP	7-day streak
3	🔥	30-Day Streak	A whole month of consistency	500 XP	30-day streak
4	⭐	Task Master	Complete 100 tasks	300 XP	100 tasks done
5	🛡️	Level 10	Reach level 10	200 XP	Level ≥ 10
6	⚡	Hard Worker	Complete 5 high-priority tasks	150 XP	5 high tasks done
🎨 Screenshots
Page	Preview
Landing Page	https://screenshots/landing.png
Dashboard	https://screenshots/dashboard.png
Tasks with Subtasks	https://screenshots/tasks.png
Achievements	https://screenshots/achievements.png
Profile	https://screenshots/profile.png
📸 Add your screenshots in screenshots/ folder

🗺️ Roadmap
☑ User Authentication (JWT)
☑ Task CRUD with filters
☑ SubTasks with progress tracking
☑ XP & Level-up system
☑ Achievement system (6 medals)
☑ Daily streak tracking
☑ Profile picture upload
☑ Dark gaming theme
□ Google & GitHub OAuth login
□ Leaderboard
□ Email notifications
□ PWA support
🤝 Contributing
Contributions are what make the open-source community amazing! Any contributions you make are greatly appreciated.

Fork the Project

Create your Feature Branch (git checkout -b feature/AmazingFeature)

Commit your Changes (git commit -m 'Add some AmazingFeature')

Push to the Branch (git push origin feature/AmazingFeature)

Open a Pull Request

📝 License
Distributed under the MIT License. See LICENSE for more information.

📧 Contact
Mohamad Parsa

GitHub: @Mpyj

Email: mpyjangande@gmail.com

🙏 Acknowledgments
FastAPI

SQLAlchemy

PostgreSQL

<p align="right">(<a href="#readme-top">back to top</a>)</p> ```