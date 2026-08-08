# 🎮 QuestBoard - مدیریت تسک با سیستم بازی‌گونه

QuestBoard یک برنامه مدیریت وظایف با المان‌های گیمینگ است که کارهای روزانه را به یک ماجراجویی تبدیل می‌کند.

تسک‌ها را انجام بده، XP بگیر، لول آپ کن، دستاورد باز کن، استریک روزانه بساز و پیشرفت خودت را مثل یک بازی دنبال کن.

---

# ✨ ویژگی‌ها

## 🔐 احراز هویت

* ثبت‌نام و ورود کاربران
* احراز هویت با JWT
* مدیریت پروفایل
* تغییر رمز عبور

## 📋 مدیریت تسک‌ها

* ساخت، ویرایش و حذف تسک
* تعیین اولویت
* تعیین تاریخ انجام
* فیلتر کردن تسک‌ها

## 📝 زیرتسک‌ها و پیشرفت

* تقسیم تسک‌ها به مراحل کوچک‌تر
* نمایش میزان پیشرفت انجام کار

## ⚡ سیستم XP و Level

* دریافت XP با انجام تسک‌ها
* ارتقای سطح کاربر

## 🏆 سیستم دستاوردها

* باز کردن مدال‌ها و Achievement های مختلف

## 🔥 استریک روزانه

* دنبال کردن فعالیت روزانه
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

| بخش         | تکنولوژی                     |
| ----------- | ---------------------------- |
| بک‌اند      | Python 3.11 + FastAPI        |
| دیتابیس     | PostgreSQL                   |
| ORM         | SQLAlchemy                   |
| احراز هویت  | JWT + bcrypt                 |
| فرانت‌اند   | HTML + CSS + JavaScript خالص |
| مستندات API | Swagger UI                   |

---

# 📂 ساختار پروژه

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

# 🚀 راه‌اندازی پروژه

## پیش‌نیازها

* Python 3.10+
* PostgreSQL
* pip

---

## نصب بک‌اند

کلون کردن پروژه:

```bash
git clone https://github.com/Mpyj/questboard.git

cd questboard/backend
```

ساخت محیط مجازی:

```bash
python -m venv venv
```

فعال‌سازی:

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

نصب وابستگی‌ها:

```bash
pip install -r requirements.txt
```

---

# ⚙️ تنظیمات Environment

یک فایل `.env` بساز:

```env
DATABASE_URL=postgresql://postgres:password@localhost:5432/task_manager_db

SECRET_KEY=your-secret-key

ALGORITHM=HS256

ACCESS_TOKEN_EXPIRE_MINUTES=30
```

---

# 🗄️ ساخت دیتابیس

```bash
psql -U postgres -c "CREATE DATABASE task_manager_db;"
```

---

# ▶️ اجرای سرور

```bash
uvicorn app.main:app --reload --port 8000
```

مستندات API:

```
http://127.0.0.1:8000/docs
```

---

# 🌐 اجرای فرانت‌اند

فایل زیر را در مرورگر باز کنید:

```
frontend/index.html
```

یا از Live Server در VS Code استفاده کنید.

---

# 📡 API ها

## احراز هویت

| متد  | مسیر                    | نیاز به احراز |
| ---- | ----------------------- | ------------- |
| POST | `/auth/register`        | ❌             |
| POST | `/auth/login`           | ❌             |
| GET  | `/auth/me`              | ✅             |
| PUT  | `/auth/update-profile`  | ✅             |
| PUT  | `/auth/change-password` | ✅             |
| POST | `/auth/upload-avatar`   | ✅             |

---

## تسک‌ها

| متد    | مسیر               | نیاز به احراز |
| ------ | ------------------ | ------------- |
| GET    | `/tasks/`          | ✅             |
| POST   | `/tasks/`          | ✅             |
| PUT    | `/tasks/{id}`      | ✅             |
| PUT    | `/tasks/{id}/done` | ✅             |
| DELETE | `/tasks/{id}`      | ✅             |

---

# 🏆 دستاوردها

| آیکون | دستاورد           | XP  |
| ----- | ----------------- | --- |
| ✅     | انجام اولین تسک   | 50  |
| 📅    | استریک ۷ روزه     | 100 |
| 🔥    | استریک ۳۰ روزه    | 500 |
| ⭐     | انجام ۱۰۰ تسک     | 300 |
| 🛡️   | رسیدن به Level 10 | 200 |
| ⚡     | انجام ۵ تسک سخت   | 150 |

---

# 📸 تصاویر پروژه

تصاویر را داخل پوشه زیر قرار دهید:

```text
screenshots/
```

نمونه:

```text
screenshots/
├── landing.png
├── dashboard.png
├── tasks.png
├── achievements.png
└── profile.png
```

---

# 🗺️ نقشه راه

## انجام شده

* ✅ احراز هویت
* ✅ مدیریت تسک‌ها
* ✅ زیرتسک‌ها
* ✅ سیستم XP
* ✅ سیستم Level
* ✅ دستاوردها
* ✅ استریک روزانه
* ✅ آپلود آواتار

## برنامه‌های آینده

* ⬜ ورود با Google/GitHub
* ⬜ لیدربورد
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
