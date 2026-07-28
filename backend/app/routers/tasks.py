# app/routers/tasks.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.sql import func
from typing import List, Optional
from datetime import date, datetime, timezone

from app.database import get_db
from app.models import User, Task, TaskStatusEnum, PriorityEnum
from app.schemas import TaskCreate, TaskUpdate, TaskOut
from app.utils import get_current_user
from app.services import add_xp, update_streak

router = APIRouter(prefix="/tasks", tags=["Tasks"])

# ============ دریافت همه تسک‌ها ============
@router.get("/", response_model=List[TaskOut])
def get_tasks(
    status_filter: Optional[str] = None,
    priority_filter: Optional[str] = None,
    date_filter: Optional[str] = None,  # today, tomorrow, week, month
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    query = db.query(Task).filter(Task.user_id == current_user.id)
    
    # فیلتر وضعیت
    if status_filter:
        query = query.filter(Task.status == status_filter)
    
    # فیلتر اولویت
    if priority_filter:
        query = query.filter(Task.priority == priority_filter)
    
    # فیلتر تاریخ
    today = date.today()
    if date_filter == "today":
        query = query.filter(Task.due_date == today)
    elif date_filter == "tomorrow":
        query = query.filter(Task.due_date == today.replace(day=today.day + 1))
    elif date_filter == "week":
        end_of_week = today.replace(day=today.day + 7)
        query = query.filter(Task.due_date.between(today, end_of_week))
    elif date_filter == "month":
        query = query.filter(
            Task.due_date >= today,
            Task.due_date <= today.replace(month=today.month % 12 + 1, day=1)
        )
    
    tasks = query.order_by(Task.due_date.asc()).all()
    return tasks

# ============ افزودن تسک جدید ============
@router.post("/", response_model=TaskOut, status_code=status.HTTP_201_CREATED)
def create_task(
    task_data: TaskCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    new_task = Task(
        user_id=current_user.id,
        title=task_data.title,
        description=task_data.description,
        priority=task_data.priority,
        due_date=task_data.due_date,
        xp_reward=task_data.xp_reward,
        is_repeatable=task_data.is_repeatable,
        repeat_interval=task_data.repeat_interval
    )
    
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    
    return new_task

# ============ علامت‌گذاری به عنوان انجام‌شده ============
@router.put("/{task_id}/done")
def complete_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    task = db.query(Task).filter(
        Task.id == task_id,
        Task.user_id == current_user.id
    ).first()
    
    if not task:
        raise HTTPException(status_code=404, detail="تسک پیدا نشد")
    
    if task.status == TaskStatusEnum.DONE:
        raise HTTPException(status_code=400, detail="این تسک قبلاً انجام شده")
    
    # تغییر وضعیت
    task.status = TaskStatusEnum.DONE
    task.completed_at = datetime.now(timezone.utc)
    
    # اضافه کردن XP
    xp_result = add_xp(current_user, task.xp_reward, db)
    
    # آپدیت استریک
    update_streak(current_user, db)
    
    db.commit()
    
    return {
        "message": "تسک با موفقیت انجام شد",
        **xp_result
    }

# ============ ویرایش تسک ============
@router.put("/{task_id}", response_model=TaskOut)
def update_task(
    task_id: int,
    task_data: TaskUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    task = db.query(Task).filter(
        Task.id == task_id,
        Task.user_id == current_user.id
    ).first()
    
    if not task:
        raise HTTPException(status_code=404, detail="تسک پیدا نشد")
    
    # به‌روزرسانی فیلدها
    update_data = task_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(task, field, value)
    
    db.commit()
    db.refresh(task)
    return task

# ============ حذف تسک ============
@router.delete("/{task_id}")
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    task = db.query(Task).filter(
        Task.id == task_id,
        Task.user_id == current_user.id
    ).first()
    
    if not task:
        raise HTTPException(status_code=404, detail="تسک پیدا نشد")
    
    db.delete(task)
    db.commit()
    
    return {"message": "تسک با موفقیت حذف شد"}