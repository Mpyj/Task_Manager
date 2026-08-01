<a name="readme-top"></a>

<!-- PROJECT LOGO -->
<br />
<div align="center">
  <img src="frontend/assets/images/photo_6010576770073038349_y.jpg" alt="QuestBoard Banner" style="border-radius: 12px; max-width: 800px; width: 100%;">
  
  <h1 align="center">🎮 QuestBoard</h1>
  
  <p align="center">
    یه اپلیکیشن مدیریت تسک با سیستم بازی‌گونه که کارهای روزمره رو تبدیل به یه ماجراجویی حماسی می‌کنه!
    <br />
    <a href="https://github.com/Mpyj/questboard"><strong>مشاهده مستندات »</strong></a>
    <br />
    <br />
    <a href="#-تصاویر">تصاویر</a>
    ·
    <a href="https://github.com/Mpyj/questboard/issues">گزارش باگ</a>
    ·
    <a href="https://github.com/Mpyj/questboard/issues">درخواست ویژگی</a>
  </p>
</div>

<!-- TABLE OF CONTENTS -->
<details>
  <summary>📑 فهرست مطالب</summary>
  <ol>
    <li><a href="#-درباره-پروژه">درباره پروژه</a></li>
    <li><a href="#-ویژگی‌ها">ویژگی‌ها</a></li>
    <li><a href="#-تکنولوژی‌ها">تکنولوژی‌ها</a></li>
    <li><a href="#-ساختار-پروژه">ساختار پروژه</a></li>
    <li><a href="#-راه‌اندازی">راه‌اندازی</a>
      <ul>
        <li><a href="#پیش‌نیازها">پیش‌نیازها</a></li>
        <li><a href="#راه‌اندازی-بک‌اند">راه‌اندازی بک‌اند</a></li>
        <li><a href="#راه‌اندازی-فرانت‌اند">راه‌اندازی فرانت‌اند</a></li>
      </ul>
    </li>
    <li><a href="#-api-ها">API ها</a></li>
    <li><a href="#-دستاوردها">دستاوردها</a></li>
    <li><a href="#-تصاویر">تصاویر</a></li>
    <li><a href="#-نقشه-راه">نقشه راه</a></li>
    <li><a href="#-مشارکت">مشارکت</a></li>
    <li><a href="#-مجوز">مجوز</a></li>
    <li><a href="#-ارتباط">ارتباط</a></li>
    <li><a href="#-تقدیر">تقدیر</a></li>
  </ol>
</details>

---

## 📖 درباره پروژه

QuestBoard یه اپلیکیشن فول‌استک مدیریت تسک با **سیستم گیمیفیکیشن** هست که بهره‌وری رو شیرین و لذت‌بخش می‌کنه. به جای لیست‌های خسته‌کننده، کاربرا **XP** می‌گیرن، **لول آپ** می‌کنن، **دستاورد** باز می‌کنن و **استریک روزانه** می‌سازن – درست مثل یه بازی ویدیویی.

### چرا QuestBoard؟

- 🎮 **تجربه بازی‌گونه**: هر تسک بهت XP میده. لول آپ کن و پیشرفتت رو حس کن.
- 📊 **پیگیری پیشرفت**: زیرتسک‌ها با نوار پیشرفت بصری برای هر تسک.
- 🏆 **باانگیزه بمون**: ۶ دستاورد منحصربه‌فرد رو باز کن.
- 🔥 **عادت بساز**: سیستم استریک روزانه، استمرار رو تشویق می‌کنه.

---

## ✨ ویژگی‌ها

| دسته | ویژگی‌ها |
|----------|----------|
| 🔐 **احراز هویت** | ثبت‌نام، ورود، توکن JWT، تغییر رمز، به‌روزرسانی پروفایل |
| 📋 **تسک‌ها** | عملیات CRUD، سطوح اولویت (بالا/متوسط/پایین)، تاریخ سررسید، فیلترها |
| 📝 **زیرتسک‌ها** | تقسیم تسک به مراحل کوچیک‌تر، تیک زدن انجام، نوار پیشرفت بصری |
| ⚡ **گیمیفیکیشن** | کسب XP، سیستم لول‌آپ، سکه، روزهای استریک |
| 🏆 **دستاوردها** | ۶ مدال قابل بازشدن با شرایط و جوایز XP |
| 📊 **تحلیل** | تاریخچه تسک‌ها، آمار هفتگی، نرخ تکمیل |
| 🖼️ **پروفایل** | آپلود آواتار، داشبورد آمار شخصی |
| 🎨 **UI/UX** | تم تیره گیمینگ، طراحی واکنش‌گرا، انیمیشن‌های روان |

---

## 🛠️ تکنولوژی‌ها

| لایه | تکنولوژی | نسخه |
|-------|------------|---------|
| **فریم‌ورک بک‌اند** | FastAPI | 0.109+ |
| **دیتابیس** | PostgreSQL | 14+ |
| **ORM** | SQLAlchemy | 2.0+ |
| **احراز هویت** | JWT (python-jose) + bcrypt | - |
| **اعتبارسنجی** | Pydantic v2 | 2.5+ |
| **فرانت‌اند** | HTML/CSS/JS خالص | - |
| **مستندات API** | Swagger UI (OpenAPI) | خودکار |

---

## 📂 ساختار پروژه
questboard/
├── backend/ # بک‌اند FastAPI
│ ├── app/
│ │ ├── init.py
│ │ ├── main.py # نقطه شروع برنامه
│ │ ├── database.py # اتصال PostgreSQL و سشن
│ │ ├── models.py # مدل‌های SQLAlchemy
│ │ ├── schemas.py # اسکیمای اعتبارسنجی Pydantic
│ │ ├── utils.py # مدیریت JWT و هش پسورد
│ │ ├── services.py # منطق سیستم XP و دستاوردها
│ │ ├── seed.py # اضافه کردن داده‌های اولیه
│ │ └── routers/
│ │ ├── auth.py # endpointهای احراز هویت
│ │ ├── tasks.py # endpointهای CRUD تسک و زیرتسک
│ │ └── profile.py # endpointهای پروفایل و آمار
│ ├── uploads/avatars/ # عکس‌های پروفایل
│ ├── requirements.txt # وابستگی‌های پایتون
│ └── .env # متغیرهای محیطی
│
└── frontend/ # فرانت‌اند استاتیک
├── index.html # صفحه فرود
├── assets/
│ ├── css/style.css # استایل تم تیره
│ ├── js/
│ │ ├── api.js # لایه ارتباط با API
│ │ ├── auth.js # منطق احراز هویت
│ │ ├── dashboard.js # داده‌های داشبورد
│ │ └── tasks.js # مدیریت تسک و زیرتسک
│ └── images/ # تصاویر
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

- **Python** 3.10 یا بالاتر
- **PostgreSQL** 14 یا بالاتر
- **pip**
- **Git**

### راه‌اندازی بک‌اند

1. **کلون کردن مخزن:**
   ```bash
   git clone https://github.com/Mpyj/questboard.git
   cd questboard/backend
محیط مجازی:

bash
python -m venv venv
venv\Scripts\activate   # ویندوز
نصب وابستگی‌ها:

bash
pip install -r requirements.txt
تنظیم .env:

env
DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@localhost:5432/task_manager_db
SECRET_KEY=your-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
ساخت دیتابیس و اجرا:

bash
psql -U postgres -c "CREATE DATABASE task_manager_db;"
uvicorn app.main:app --reload --port 8000
python -m app.seed
راه‌اندازی فرانت‌اند
فایل frontend/index.html رو توی مرورگر باز کن یا از Live Server استفاده کن.

📡 API ها
🔐 احراز هویت
متد	مسیر	Auth	توضیح
POST	/auth/register	❌	ثبت‌نام
POST	/auth/login	❌	ورود و دریافت توکن
GET	/auth/me	✅	اطلاعات کاربر
PUT	/auth/update-profile	✅	ویرایش پروفایل
PUT	/auth/change-password	✅	تغییر رمز
POST	/auth/upload-avatar	✅	آپلود عکس
📋 تسک‌ها
متد	مسیر	Auth	توضیح
GET	/tasks/	✅	لیست تسک‌ها
POST	/tasks/	✅	ساخت تسک
PUT	/tasks/{id}/done	✅	تکمیل تسک (+XP)
DELETE	/tasks/{id}	✅	حذف تسک
📝 زیرتسک‌ها
متد	مسیر	Auth	توضیح
POST	/tasks/{id}/subtasks	✅	اضافه کردن زیرتسک
PUT	/tasks/subtasks/{id}/toggle	✅	تیک زدن زیرتسک
DELETE	/tasks/subtasks/{id}	✅	حذف زیرتسک
📊 پروفایل
متد	مسیر	Auth	توضیح
GET	/profile/stats	✅	آمار کاربر
GET	/profile/achievements	✅	دستاوردها
GET	/profile/history	✅	تاریخچه
🏆 دستاوردها
#	نام	توضیح	XP
۱	✅ اولین تسک	اولین تسکت رو کامل کن	۵۰
۲	📅 ۷ روز پیاپی	یه هفته کامل فعالیت کن	۱۰۰
۳	🔥 ۳۰ روز پیاپی	یه ماه کامل پشتکار	۵۰۰
۴	⭐ استاد تسک	۱۰۰ تسک انجام بده	۳۰۰
۵	🛡️ لول ۱۰	به لول ۱۰ برس	۲۰۰
۶	⚡ سخت‌کوش	۵ تسک با اولویت بالا	۱۵۰
🎨 تصاویر
صفحه	پیش‌نمایش
صفحه فرود	https://screenshots/landing.png
داشبورد	https://screenshots/dashboard.png
تسک‌ها	https://screenshots/tasks.png
دستاوردها	https://screenshots/achievements.png
پروفایل	https://screenshots/profile.png
🗺️ نقشه راه
☑ احراز هویت
☑ CRUD تسک با فیلتر
☑ زیرتسک‌ها با نوار پیشرفت
☑ سیستم XP و لول‌آپ
☑ دستاوردها
☑ استریک روزانه
☑ آپلود عکس
□ ورود با گوگل/گیت‌هاب
□ لیدربورد
□ PWA
🤝 مشارکت
۱. Fork کن
۲. برنچ بساز (git checkout -b feature/AmazingFeature)
۳. Commit بزن
۴. Push کن
۵. Pull Request باز کن

📝 مجوز
تحت مجوز MIT.

📧 ارتباط
Mohamad Parsa

GitHub: @Mpyj

Email: mpyjangande@gmail.com

<p align="right">(<a href="#readme-top">بازگشت به بالا</a>)</p> ```