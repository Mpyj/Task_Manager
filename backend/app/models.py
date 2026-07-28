# app/models.py
from sqlalchemy import Column, Integer, BigInteger, String, DateTime, Boolean, Text, ForeignKey, Date, Enum as SQLEnum
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.database import Base
import enum

# ============ Enums ============
class PriorityEnum(str, enum.Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

class TaskStatusEnum(str, enum.Enum):
    TODO = "todo"
    DONE = "done"
    OVERDUE = "overdue"

# ============ مدل کاربر ============
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(100), nullable=True)
    avatar_style = Column(Integer, default=1)  # 1-4 برای استایل‌های مختلف
    
    # سیستم XP و سطح
    xp = Column(BigInteger, default=0)
    level = Column(Integer, default=1)
    coins = Column(Integer, default=0)  # سکه‌های بازی
    
    # وضعیت کاربر
    is_active = Column(Boolean, default=True, nullable=False)
    is_admin = Column(Boolean, default=False, nullable=False)
    
    # زمان‌ها
    created_at = Column(DateTime(timezone=True), server_default=func.now(), default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), default=func.now())
    last_login = Column(DateTime(timezone=True), nullable=True)
    
    # استریک روزانه
    streak_days = Column(Integer, default=0)
    last_activity_date = Column(Date, nullable=True)
    
    # بالاترین رکوردها
    highest_xp_day = Column(Integer, default=0)  # بیشترین XP در یک روز
    
    # روابط
    tasks = relationship("Task", back_populates="user")
    achievements = relationship("UserAchievement", back_populates="user")

# ============ مدل تسک ============
class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    priority = Column(SQLEnum(PriorityEnum), default=PriorityEnum.MEDIUM)
    status = Column(SQLEnum(TaskStatusEnum), default=TaskStatusEnum.TODO)
    
    # تاریخ‌ها
    due_date = Column(Date, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), default=func.now())
    completed_at = Column(DateTime(timezone=True), nullable=True)
    
    # ویژگی‌های گیمیفیکیشن
    xp_reward = Column(Integer, default=10)  # XP که برای انجام این تسک می‌گیرید
    is_repeatable = Column(Boolean, default=False)
    repeat_interval = Column(String(20), nullable=True)  # daily, weekly, monthly
    
    # روابط
    user = relationship("User", back_populates="tasks")

# ============ مدل دستاورد ============
class Achievement(Base):
    __tablename__ = "achievements"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    description = Column(String(300), nullable=False)
    icon = Column(String(50), nullable=False)  # اسم آیکون
    xp_reward = Column(Integer, default=50)
    condition_type = Column(String(50), nullable=False)  # tasks_count, streak_days, level_reach
    condition_value = Column(Integer, nullable=False)  # مقدار مورد نیاز
    
    # روابط
    users = relationship("UserAchievement", back_populates="achievement")

# ============ جدول واسط کاربر-دستاورد ============
class UserAchievement(Base):
    __tablename__ = "user_achievements"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    achievement_id = Column(Integer, ForeignKey("achievements.id", ondelete="CASCADE"), nullable=False)
    unlocked_at = Column(DateTime(timezone=True), server_default=func.now(), default=func.now())
    
    # روابط
    user = relationship("User", back_populates="achievements")
    achievement = relationship("Achievement", back_populates="users")

# ============ مدل چالش روزانه ============
class DailyChallenge(Base):
    __tablename__ = "daily_challenges"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    target_count = Column(Integer, nullable=False)  # تعداد تسک مورد نیاز
    xp_reward = Column(Integer, default=100)
    coin_reward = Column(Integer, default=50)
    date = Column(Date, nullable=False, unique=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), default=func.now())

# ============ مدل پیشرفت کاربر در چالش ============
class UserChallenge(Base):
    __tablename__ = "user_challenges"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    challenge_id = Column(Integer, ForeignKey("daily_challenges.id", ondelete="CASCADE"), nullable=False)
    progress = Column(Integer, default=0)  # تعداد تسک انجام شده
    completed = Column(Boolean, default=False)