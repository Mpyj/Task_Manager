from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import Optional, List
from datetime import datetime, date
import re


# ============ ثبت‌نام ============
class UserCreate(BaseModel):
    username: str = Field(
        ...,
        min_length=3,
        max_length=50,
        pattern=r"^[a-zA-Z0-9_]+$",
        description="نام کاربری (فقط حروف انگلیسی، اعداد و _)"
    )
    email: EmailStr = Field(..., description="ایمیل معتبر")
    password: str = Field(
        ...,
        min_length=8,
        max_length=128,
        description="رمز عبور (حداقل ۸ کاراکتر)"
    )
    full_name: Optional[str] = Field(None, max_length=100)

    @field_validator("password")
    @classmethod
    def validate_password_strength(cls, v: str) -> str:
        if not re.search(r"[A-Z]", v):
            raise ValueError("رمز عبور باید حداقل یک حرف بزرگ داشته باشد")
        if not re.search(r"[a-z]", v):
            raise ValueError("رمز عبور باید حداقل یک حرف کوچک داشته باشد")
        if not re.search(r"\d", v):
            raise ValueError("رمز عبور باید حداقل یک عدد داشته باشد")
        return v


# ============ لاگین ============
class UserLogin(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    password: str = Field(..., min_length=1)


# ============ نمایش کاربر ============
class UserOut(BaseModel):
    id: int
    username: str
    email: str
    full_name: Optional[str]
    avatar_url: Optional[str] = None
    xp: int
    level: int
    is_active: bool
    is_admin: bool
    created_at: datetime
    last_login: Optional[datetime]
    streak_days: int

    model_config = {"from_attributes": True}


# ============ تغییر رمز ============
class ChangePassword(BaseModel):
    current_password: str
    new_password: str = Field(..., min_length=8, max_length=128)

    @field_validator("new_password")
    @classmethod
    def validate_new_password(cls, v: str) -> str:
        if not re.search(r"[A-Z]", v):
            raise ValueError("رمز عبور جدید باید حداقل یک حرف بزرگ داشته باشد")
        if not re.search(r"[a-z]", v):
            raise ValueError("رمز عبور جدید باید حداقل یک حرف کوچک داشته باشد")
        if not re.search(r"\d", v):
            raise ValueError("رمز عبور جدید باید حداقل یک عدد داشته باشد")
        return v


# ============ به‌روزرسانی پروفایل ============
class UserUpdate(BaseModel):
    username: Optional[str] = Field(None, min_length=3, max_length=50, pattern=r"^[a-zA-Z0-9_]+$")
    full_name: Optional[str] = Field(None, max_length=100)
    email: Optional[EmailStr] = None


# ============ توکن JWT ============
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    username: Optional[str] = None


# ============ زیرتسک‌ها (SubTasks) ============
class SubTaskCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)


class SubTaskOut(BaseModel):
    id: int
    task_id: int
    title: str
    is_done: bool
    created_at: datetime
    completed_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


# ============ تسک‌ها ============
class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = None
    priority: Optional[str] = "medium"
    due_date: Optional[date] = None
    xp_reward: Optional[int] = 10
    is_repeatable: Optional[bool] = False


class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = None
    priority: Optional[str] = None
    due_date: Optional[date] = None
    is_repeatable: Optional[bool] = None


class TaskOut(BaseModel):
    id: int
    user_id: int
    title: str
    description: Optional[str]
    priority: str
    status: str
    due_date: Optional[date]
    created_at: datetime
    completed_at: Optional[datetime]
    xp_reward: int
    is_repeatable: bool
    repeat_interval: Optional[str]
    subtasks: List[SubTaskOut] = []

    model_config = {"from_attributes": True}