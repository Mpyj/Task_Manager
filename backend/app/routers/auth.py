from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from sqlalchemy.sql import func
from datetime import timedelta
from fastapi import UploadFile, File
import os
import uuid
from fastapi.responses import FileResponse
from app.database import get_db
from app.models import User
from app.schemas import UserCreate, UserOut, Token, ChangePassword, UserUpdate
from app.utils import (
    get_password_hash,
    verify_password,
    create_access_token,
    get_current_user,
    ACCESS_TOKEN_EXPIRE_MINUTES
)

router = APIRouter(prefix="/auth", tags=["Authentication"])


# ============ ثبت‌نام ============
@router.post("/register", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def register(user_data: UserCreate, db: Session = Depends(get_db)):
    # بررسی وجود نام کاربری
    if db.query(User).filter(User.username == user_data.username).first():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="این نام کاربری قبلاً ثبت شده است"
        )

    # بررسی وجود ایمیل
    if db.query(User).filter(User.email == user_data.email).first():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="این ایمیل قبلاً ثبت شده است"
        )

    # هش کردن رمز عبور و ساخت کاربر
    hashed_password = get_password_hash(user_data.password)
    new_user = User(
        username=user_data.username,
        email=user_data.email,
        hashed_password=hashed_password,
        full_name=user_data.full_name,
        xp=0,
        level=1,
        is_active=True,
        is_admin=False
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


# ============ لاگین ============
@router.post("/login", response_model=Token)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    # پیدا کردن کاربر
    user = db.query(User).filter(User.username == form_data.username).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="نام کاربری یا رمز عبور اشتباه است",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # بررسی فعال بودن حساب
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="حساب کاربری شما غیرفعال شده است"
        )

    # بررسی رمز عبور
    if not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="نام کاربری یا رمز عبور اشتباه است",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # به‌روزرسانی زمان آخرین ورود
    user.last_login = func.now()
    db.commit()

    # ساخت توکن JWT
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username},
        expires_delta=access_token_expires
    )

    return {"access_token": access_token, "token_type": "bearer"}


# ============ اطلاعات کاربر جاری ============
@router.get("/me", response_model=UserOut)
def get_me(current_user: User = Depends(get_current_user)):
    return current_user


# ============ تغییر رمز عبور ============
@router.put("/change-password")
def change_password(
    data: ChangePassword,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # بررسی رمز عبور فعلی
    if not verify_password(data.current_password, current_user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="رمز عبور فعلی اشتباه است"
        )

    # بروزرسانی رمز عبور
    current_user.hashed_password = get_password_hash(data.new_password)
    db.commit()

    return {"message": "رمز عبور با موفقیت تغییر کرد"}


# ============ به‌روزرسانی پروفایل ============
@router.put("/update-profile", response_model=UserOut)
def update_profile(
    data: UserUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # به‌روزرسانی نام کاربری
    if data.username is not None:
        existing = db.query(User).filter(
            User.username == data.username,
            User.id != current_user.id
        ).first()
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="این نام کاربری قبلاً توسط کاربر دیگری استفاده شده است"
            )
        current_user.username = data.username

    # به‌روزرسانی نام کامل
    if data.full_name is not None:
        current_user.full_name = data.full_name

    # به‌روزرسانی ایمیل
    if data.email is not None:
        existing = db.query(User).filter(
            User.email == data.email,
            User.id != current_user.id
        ).first()
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="این ایمیل قبلاً توسط کاربر دیگری استفاده شده است"
            )
        current_user.email = data.email

    db.commit()
    db.refresh(current_user)
    return current_user


# پوشه ذخیره عکس‌ها
UPLOAD_DIR = "uploads/avatars"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# ============ آپلود عکس پروفایل ============
@router.post("/upload-avatar")
async def upload_avatar(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # چک کردن نوع فایل
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="فقط عکس مجاز است")
    
    # چک کردن سایز (حداکثر ۲ مگابایت)
    contents = await file.read()
    if len(contents) > 2 * 1024 * 1024:
        raise HTTPException(status_code=400, detail="سایز عکس باید کمتر از ۲ مگابایت باشد")
    
    # ساخت اسم یکتا
    ext = file.filename.split(".")[-1] if "." in file.filename else "jpg"
    filename = f"{uuid.uuid4()}.{ext}"
    filepath = os.path.join(UPLOAD_DIR, filename)
    
    # ذخیره فایل
    with open(filepath, "wb") as f:
        f.write(contents)
    
    # پاک کردن عکس قبلی
    if current_user.avatar_url:
        old_path = os.path.join(UPLOAD_DIR, os.path.basename(current_user.avatar_url))
        if os.path.exists(old_path):
            os.remove(old_path)
    
    # آپدیت کاربر
    current_user.avatar_url = f"/uploads/avatars/{filename}"
    db.commit()
    
    return {"message": "عکس با موفقیت آپلود شد", "avatar_url": current_user.avatar_url}

# ============ دریافت عکس پروفایل ============
@router.get("/avatar/{filename}")
async def get_avatar(filename: str):
    filepath = os.path.join(UPLOAD_DIR, filename)
    if not os.path.exists(filepath):
        raise HTTPException(status_code=404, detail="عکس پیدا نشد")
    return FileResponse(filepath)