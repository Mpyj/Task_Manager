# 🎮 QuestBoard - مدیریت تسک با سیستم بازی‌گونه

<p align="center">
  یک برنامه مدیریت وظایف با المان‌های گیمینگ برای تبدیل کارهای روزانه به یک ماجراجویی.
</p>

تسک‌ها را انجام بده، XP دریافت کن، لول آپ کن، دستاورد باز کن، استریک روزانه بساز و میزان پیشرفت خودت را مثل یک بازی دنبال کن.

---

## 🌐 زبان

* 🇺🇸 English: [README.md](README.md)
* 🇮🇷 فارسی

---

# ✨ ویژگی‌ها

## 🔐 احراز هویت

* ثبت‌نام و ورود کاربران
* احراز هویت مبتنی بر JWT
* مدیریت پروفایل
* مدیریت رمز عبور

## 📋 مدیریت تسک‌ها

* ساخت، ویرایش و حذف تسک‌ها
* تعیین اولویت برای تسک‌ها
* اضافه کردن تاریخ انجام
* فیلتر کردن تسک‌ها

## 📝 زیرتسک‌ها و پیگیری پیشرفت

* تقسیم کارهای بزرگ به مراحل کوچک‌تر
* نمایش میزان پیشرفت انجام کار

## ⚡ سیستم XP و Level

* دریافت XP با انجام تسک‌ها
* ارتقای سطح کاربر
* دنبال کردن مسیر پیشرفت

## 🏆 سیستم دستاوردها

* باز کردن Achievement های مختلف
* جمع‌آوری مدال‌ها

## 🔥 سیستم استریک روزانه

* دنبال کردن فعالیت‌های روزانه
* ساخت عادت‌های بهتر

## 📊 آمار و تاریخچه

* مشاهده تاریخچه تسک‌ها
* بررسی میزان بهره‌وری شخصی

## 🖼️ آپلود آواتار

* قرار دادن تصویر پروفایل شخصی

## 🎨 رابط کاربری گیمینگ

* تم تاریک
* طراحی واکنش‌گرا

---

# 🛠️ تکنولوژی‌ها

| بخش         | تکنولوژی                      |
| ----------- | ----------------------------- |
| بک‌اند      | Python 3.11 + FastAPI         |
| دیتابیس     | PostgreSQL                    |
| ORM         | SQLAlchemy                    |
| احراز هویت  | JWT + bcrypt                  |
| فرانت‌اند   | HTML, CSS, Vanilla JavaScript |
| مستندات API | Swagger UI                    |

---

# 📂 ساختار پروژه

```text id="hj5n3s"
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

# 🚀 راه‌اندازی پروژه

## پیش‌نیازها

قبل از اجرا مطمئن شوید موارد زیر نصب هستند:

* Python 3.10+
* PostgreSQL
* pip

---

# ⚙️ نصب بک‌اند

کلون کردن پروژه:

```bash id="b5r7ra"
git clone https://github.com/Mpyj/questboard.git

cd questboard/backend
```

ساخت محیط مجازی:

```bash id="f9y0i6"
python -m venv venv
```

فعال‌سازی محیط مجازی:

### Windows

```bash id="6x0m5s"
venv\Scripts\activate
```

### Linux / macOS

```bash id="qhjzq4"
source venv/bin/activate
```

نصب وابستگی‌ها:

```bash id="6aj52d"
pip install -r requirements.txt
```

---

# 🔑 تنظیم متغیرهای محیطی

یک فایل `.env` داخل پوشه backend بسازید:

```env id="2gl3gc"
DATABASE_URL=postgresql://postgres:password@localhost:5432/task_manager_db

SECRET_KEY=your-secret-key

ALGORITHM=HS256

ACCESS_TOKEN_EXPIRE_MINUTES=30
```

---

# 🗄️ ساخت دیتابیس

ساخت دیتابیس:

```bash id="7zqf9u"
psql -U postgres -c "CREATE DATABASE task_manager_db;"
```

---

# ▶️ اجرای بک‌اند

اجرای سرور FastAPI:

```bash id="h67p8u"
uvicorn app.main:app --reload --port 8000
```

مستندات API:

```text id="w7t8kd"
http://127.0.0.1:8000/docs
```

---

# 🌐 اجرای فرانت‌اند

فایل زیر را در مرورگر باز کنید:

```text id="tq6x5w"
frontend/index.html
```

همچنین می‌توانید از افزونه Live Server در VS Code استفاده کنید.

---

# 📡 API ها

## احراز هویت

| متد  | مسیر                    | احراز هویت |
| ---- | ----------------------- | ---------- |
| POST | `/auth/register`        | ❌          |
| POST | `/auth/login`           | ❌          |
| GET  | `/auth/me`              | ✅          |
| PUT  | `/auth/update-profile`  | ✅          |
| PUT  | `/auth/change-password` | ✅          |
| POST | `/auth/upload-avatar`   | ✅          |

---

## تسک‌ها

| متد    | مسیر               | احراز هویت |
| ------ | ------------------ | ---------- |
| GET    | `/tasks/`          | ✅          |
| POST   | `/tasks/`          | ✅          |
| PUT    | `/tasks/{id}`      | ✅          |
| PUT    | `/tasks/{id}/done` | ✅          |
| DELETE | `/tasks/{id}`      | ✅          |

---

## زیرتسک‌ها

| متد    | مسیر                          | احراز هویت |
| ------ | ----------------------------- | ---------- |
| POST   | `/tasks/{id}/subtasks`        | ✅          |
| PUT    | `/tasks/subtasks/{id}/toggle` | ✅          |
| DELETE | `/tasks/subtasks/{id}`        | ✅          |

---

## پروفایل

| متد | مسیر                    | احراز هویت |
| --- | ----------------------- | ---------- |
| GET | `/profile/stats`        | ✅          |
| GET | `/profile/achievements` | ✅          |
| GET | `/profile/history`      | ✅          |

---

# 🏆 دستاوردها

| آیکون | دستاورد           | XP     |
| ----- | ----------------- | ------ |
| ✅     | انجام اولین تسک   | 50 XP  |
| 📅    | استریک ۷ روزه     | 100 XP |
| 🔥    | استریک ۳۰ روزه    | 500 XP |
| ⭐     | انجام ۱۰۰ تسک     | 300 XP |
| 🛡️   | رسیدن به Level 10 | 200 XP |
| ⚡     | انجام ۵ تسک سخت   | 150 XP |

---

# 📸 تصاویر پروژه

چند تصویر از محیط QuestBoard:

## صفحه اصلی

![صفحه اصلی](screenshots/landing.png)

## داشبورد

![داشبورد](screenshots/dashboard.png)

## تسک‌ها

![تسک‌ها](screenshots/tasks.png)

## دستاوردها

![دستاوردها](screenshots/achievements.png)

## پروفایل

![پروفایل](screenshots/profile.png)

---

# 🗺️ نقشه راه

## انجام شده

* ✅ احراز هویت کاربران
* ✅ مدیریت تسک‌ها
* ✅ زیرتسک‌ها
* ✅ سیستم XP
* ✅ سیستم Level
* ✅ دستاوردها
* ✅ استریک روزانه
* ✅ آپلود آواتار

## بهبودهای آینده

* ⬜ ورود با Google/GitHub
* ⬜ سیستم Leaderboard
* ⬜ پشتیبانی از PWA

---

# 👤 سازنده

**Mohamad Parsa**

GitHub:

https://github.com/Mpyj

---

# 📝 مجوز

این پروژه تحت مجوز MIT منتشر شده است.

---

⭐ اگر این پروژه را دوست داشتید، خوشحال می‌شوم به آن Star بدهید.
