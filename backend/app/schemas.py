from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import Optional
from datetime import datetime
import re

# ============ ثبت‌نام ============
class UserCreate(BaseModel):
    username: str = Field(
        ...,
        min_length=3,
        max_length=50,
        pattern=r"^[a-zA-Z0-9_]+$",  # فقط حروف انگلیسی، عدد و زیرخط
        description="نام کاربری (فقط حروف انگلیسی، اعداد و _)"
    )
    email: EmailStr = Field(..., description="ایمیل معتبر")
    password: str = Field(
        ...,
        min_length=8,  # افزایش حداقل طول رمز برای امنیت بیشتر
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
    password: str = Field(..., min_length=1)  # در لاگین طول را سختگیرانه نمی‌کنیم

# ============ نمایش کاربر ============
class UserOut(BaseModel):
    id: int
    username: str
    email: str
    full_name: Optional[str]
    xp: int
    level: int
    is_active: bool
    is_admin: bool
    created_at: datetime
    last_login: Optional[datetime]
    streak_days: int

    model_config = {"from_attributes": True}  # جایگزین Config در Pydantic v2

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
    full_name: Optional[str] = Field(None, max_length=100)
    email: Optional[EmailStr] = None

# ============ توکن JWT ============
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class TokenData(BaseModel):
    username: Optional[str] = None