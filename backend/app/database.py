from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
import os
from dotenv import load_dotenv

load_dotenv()

# اطلاعات اتصال به دیتابیس از فایل .env
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:your_password@localhost:5432/task_manager_db"
)

# فعال‌سازی pool_pre_ping برای بررسی اتصال قبل از استفاده (جلوگیری از خطای قطعی)
engine = create_engine(DATABASE_URL, pool_pre_ping=True)

# استفاده از sessionmaker بدون پارامتر deprecated
SessionLocal = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)

# declarative_base از sqlalchemy.orm (نسخه جدید)
Base = declarative_base()

# تابع وابستگی برای FastAPI (یا هر فریم‌ورک async)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()