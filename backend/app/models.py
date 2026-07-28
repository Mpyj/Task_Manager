from sqlalchemy import Column, Integer, BigInteger, String, DateTime, Boolean, Text
from sqlalchemy.sql import func
from app.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)  # طول ایمیل را بیشتر کردیم
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(100), nullable=True)

    # سیستم XP و سطح
    xp = Column(BigInteger, default=0)      # XP ممکن است خیلی بزرگ شود، BigInteger امن‌تر است
    level = Column(Integer, default=1)

    # وضعیت کاربر
    is_active = Column(Boolean, default=True, nullable=False)
    is_admin = Column(Boolean, default=False, nullable=False)

    # زمان‌ها
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),      # تابع SQL سرور
        default=func.now()             # مقدار پیش‌فرض در پایتون هم برای قبل از ذخیره
    )
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),      # سرور هنگام ایجاد
        onupdate=func.now(),           # به‌روزرسانی خودکار هم در سرور و هم پایتون
        default=func.now()
    )
    last_login = Column(DateTime(timezone=True), nullable=True)

    # استریک روزانه
    streak_days = Column(Integer, default=0)
    last_activity_date = Column(DateTime(timezone=True), nullable=True)

    # (اختیاری) اگر خواستید بیوگرافی یا آواتار ذخیره کنید:
    # avatar_url = Column(Text, nullable=True)
    # bio = Column(Text, nullable=True)