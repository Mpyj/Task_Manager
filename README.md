# 🎮 QuestBoard - Gamified Task Manager

Turn your daily tasks into an epic adventure! Complete tasks, earn XP, level up, unlock achievements, and build your daily streak – just like a video game.

---

## ✨ Features

- 🔐 **User Authentication** – Register, Login, JWT, profile management
- 📋 **Task Management** – CRUD tasks with priority, due date, filters
- 📝 **Subtasks & Progress** – Break tasks into steps with visual progress bar
- ⚡ **XP & Level Up** – Earn XP for completing tasks and level up
- 🏆 **Achievements** – Unlock 6 unique medals
- 🔥 **Daily Streaks** – Build habits with streak tracking
- 📊 **Statistics** – Task history and personal stats
- 🖼️ **Avatar Upload** – Custom profile picture
- 🎨 **Dark Gaming Theme** – Beautiful, responsive UI

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|------------|
| Backend | Python 3.11 + FastAPI |
| Database | PostgreSQL + SQLAlchemy |
| Authentication | JWT + bcrypt |
| Frontend | HTML, CSS, JavaScript (Vanilla) |
| API Docs | Swagger UI |

---

## 📂 Project Structure
questboard/
├── backend/ # FastAPI application
│ ├── app/
│ │ ├── main.py
│ │ ├── database.py
│ │ ├── models.py
│ │ ├── schemas.py
│ │ ├── utils.py
│ │ ├── services.py
│ │ ├── seed.py
│ │ └── routers/
│ │ ├── auth.py
│ │ ├── tasks.py
│ │ └── profile.py
│ ├── requirements.txt
│ └── .env
│
└── frontend/ # Static files
├── index.html
├── assets/
│ ├── css/
│ │ └── style.css
│ ├── js/
│ │ ├── api.js
│ │ ├── auth.js
│ │ ├── dashboard.js
│ │ └── tasks.js
│ └── images/
└── pages/
├── login.html
├── register.html
├── dashboard.html
├── tasks.html
├── profile.html
├── achievements.html
├── history.html
└── settings.html#

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- PostgreSQL
- pip

### Backend Setup

```bash
# Clone repository
git clone https://github.com/Mpyj/questboard.git
cd questboard/backend

# Create virtual environment
python -m venv venv
venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt

# Create .env file with your database credentials
# DATABASE_URL=postgresql://postgres:password@localhost:5432/task_manager_db
# SECRET_KEY=your-secret-key
# ALGORITHM=HS256
# ACCESS_TOKEN_EXPIRE_MINUTES=30

# Create database
psql -U postgres -c "CREATE DATABASE task_manager_db;"

# Run server (tables auto-created)
uvicorn app.main:app --reload --port 8000

# Seed initial data (achievements & daily challenge)
python -m app.seed
API documentation: http://127.0.0.1:8000/docs

Frontend Setup
Open frontend/index.html directly in your browser, or use Live Server in VS Code.
📡 API Endpoints
Authentication
Method	Endpoint	Auth
POST	/auth/register	No
POST	/auth/login	No
GET	/auth/me	Yes
PUT	/auth/update-profile	Yes
PUT	/auth/change-password	Yes
POST	/auth/upload-avatar	Yes
Tasks
Method	Endpoint	Auth
GET	/tasks/	Yes
POST	/tasks/	Yes
PUT	/tasks/{id}	Yes
PUT	/tasks/{id}/done	Yes
DELETE	/tasks/{id}	Yes
Subtasks
Method	Endpoint	Auth
POST	/tasks/{id}/subtasks	Yes
PUT	/tasks/subtasks/{id}/toggle	Yes
DELETE	/tasks/subtasks/{id}	Yes
Profile
Method	Endpoint	Auth
GET	/profile/stats	Yes
GET	/profile/achievements	Yes
GET	/profile/history	Yes
🏆 Achievements
Icon	Name	Description	XP
✅	First Task	Complete your first task	50
📅	7-Day Streak	Active for 7 consecutive days	100
🔥	30-Day Streak	Active for 30 consecutive days	500
⭐	100 Tasks	Complete 100 tasks	300
🛡️	Level 10	Reach level 10	200
⚡	5 Hard Tasks	Complete 5 high-priority tasks	150
📸 Screenshots
Add your screenshots in the screenshots/ folder and name them like below.

Page	Preview
Landing	https://screenshots/landing.png
Dashboard	https://screenshots/dashboard.png
Tasks	https://screenshots/tasks.png
Achievements	https://screenshots/achievements.png
Profile	https://screenshots/profile.png
🗺️ Roadmap
☑ User Authentication
☑ Task CRUD
☑ Subtasks & progress
☑ XP & Level system
☑ Achievements
☑ Streaks
☑ Avatar upload
□ Google/GitHub OAuth
□ Leaderboard
□ PWA
👤 Author
Mohamad Parsa
GitHub: @Mpyj

📝 License
MIT License – feel free to use and modify.

⭐ If you like this project, give it a star!

text

---

## 📄 فایل `README_FA.md` (فارسی - ساده و تمیز)

```markdown
# 🎮 QuestBoard - مدیریت تسک با سیستم بازی‌گونه

کارهای روزمره رو تبدیل به یه ماجراجویی کن! تسک‌ها رو انجام بده، XP بگیر، لول آپ کن، دستاورد باز کن و استریک بساز – درست مثل یه بازی.

---

## ✨ ویژگی‌ها

- 🔐 **احراز هویت** – ثبت‌نام، ورود، توکن JWT
- 📋 **مدیریت تسک** – ساخت، ویرایش، حذف و فیلتر تسک‌ها
- 📝 **زیرتسک و پیشرفت** – تقسیم تسک به مراحل با نوار پیشرفت
- ⚡ **XP و لول آپ** – با انجام تسک امتیاز بگیر و لول آپ کن
- 🏆 **دستاوردها** – ۶ مدال مختلف رو باز کن
- 🔥 **استریک روزانه** – عادت‌های مثبت بساز
- 📊 **آمار** – تاریخچه و آمار شخصی
- 🖼️ **آپلود عکس** – عکس پروفایل شخصی
- 🎨 **تم تیره گیمینگ** – طراحی زیبا و واکنش‌گرا

---

## 🛠️ تکنولوژی‌ها

| لایه | تکنولوژی |
|-------|------------|
| بک‌اند | Python 3.11 + FastAPI |
| دیتابیس | PostgreSQL + SQLAlchemy |
| احراز هویت | JWT + bcrypt |
| فرانت‌اند | HTML, CSS, JavaScript خالص |
| مستندات | Swagger UI |

---

## 📂 ساختار پروژه
questboard/
├── backend/ # برنامه FastAPI
│ ├── app/
│ │ ├── main.py
│ │ ├── database.py
│ │ ├── models.py
│ │ ├── schemas.py
│ │ ├── utils.py
│ │ ├── services.py
│ │ ├── seed.py
│ │ └── routers/
│ │ ├── auth.py
│ │ ├── tasks.py
│ │ └── profile.py
│ ├── requirements.txt
│ └── .env
│
└── frontend/ # فایل‌های استاتیک
├── index.html
├── assets/
│ ├── css/
│ ├── js/
│ └── images/
└── pages/
├── login.html
├── register.html
├── dashboard.html
├── tasks.html
├── profile.html
├── achievements.html
├── history.html
└── settings.html

text

---

## 🚀 راه‌اندازی

### پیش‌نیازها

- Python 3.10+
- PostgreSQL
- pip

### بک‌اند

```bash
git clone https://github.com/Mpyj/questboard.git
cd questboard/backend

python -m venv venv
venv\Scripts\activate   # ویندوز

pip install -r requirements.txt

# فایل .env با تنظیمات دیتابیس بساز
# DATABASE_URL=postgresql://postgres:password@localhost:5432/task_manager_db
# SECRET_KEY=your-secret-key
# ALGORITHM=HS256
# ACCESS_TOKEN_EXPIRE_MINUTES=30

psql -U postgres -c "CREATE DATABASE task_manager_db;"

uvicorn app.main:app --reload --port 8000
python -m app.seed
مستندات API: http://127.0.0.1:8000/docs

فرانت‌اند
فایل frontend/index.html را در مرورگر باز کنید یا از Live Server استفاده کنید.

📡 API ها
احراز هویت
متد	مسیر	نیاز به توکن
POST	/auth/register	خیر
POST	/auth/login	خیر
GET	/auth/me	بله
PUT	/auth/update-profile	بله
PUT	/auth/change-password	بله
POST	/auth/upload-avatar	بله
تسک‌ها
متد	مسیر	نیاز به توکن
GET	/tasks/	بله
POST	/tasks/	بله
PUT	/tasks/{id}	بله
PUT	/tasks/{id}/done	بله
DELETE	/tasks/{id}	بله
زیرتسک‌ها
متد	مسیر	نیاز به توکن
POST	/tasks/{id}/subtasks	بله
PUT	/tasks/subtasks/{id}/toggle	بله
DELETE	/tasks/subtasks/{id}	بله
پروفایل
متد	مسیر	نیاز به توکن
GET	/profile/stats	بله
GET	/profile/achievements	بله
GET	/profile/history	بله
🏆 دستاوردها
آیکون	نام	توضیح	XP
✅	اولین تسک	اولین تسک خود را انجام بده	۵۰
📅	۷ روز پیاپی	۷ روز متوالی فعال باش	۱۰۰
🔥	۳۰ روز پیاپی	۳۰ روز متوالی فعال باش	۵۰۰
⭐	۱۰۰ تسک	۱۰۰ تسک انجام بده	۳۰۰
🛡️	لول ۱۰	به لول ۱۰ برس	۲۰۰
⚡	۵ تسک سخت	۵ تسک با اولویت بالا انجام بده	۱۵۰
📸 تصاویر
تصاویر صفحات را در پوشه‌ی screenshots/ قرار دهید و با نام‌های زیر ذخیره کنید.

صفحه	پیش‌نمایش
صفحه اصلی	https://screenshots/landing.png
داشبورد	https://screenshots/dashboard.png
تسک‌ها	https://screenshots/tasks.png
دستاوردها	https://screenshots/achievements.png
پروفایل	https://screenshots/profile.png
🗺️ نقشه راه
☑ احراز هویت
☑ مدیریت تسک
☑ زیرتسک و پیشرفت
☑ سیستم XP و لول
☑ دستاوردها
☑ استریک
☑ آپلود عکس
□ ورود با گوگل/گیت‌هاب
□ لیدربورد
□ PWA
👤 سازنده
محمد پارسا
گیت‌هاب: @Mpyj

📝 مجوز
پروژه تحت مجوز MIT منتشر شده است.

⭐ اگر این پروژه را دوست داشتید، بهش ستاره بدید!