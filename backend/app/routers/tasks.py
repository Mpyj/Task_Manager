# app/routers/tasks.py
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from datetime import datetime, timezone, date
from typing import Optional, List

from app.database import get_db
from app.models import User, Task, SubTask, TaskStatusEnum
from app.schemas import TaskCreate, TaskUpdate, TaskOut, SubTaskCreate, SubTaskOut
from app.utils import get_current_user
from app.services import add_xp, update_streak

router = APIRouter(prefix="/tasks", tags=["Tasks"])


# ============ دریافت همه تسک‌ها ============
@router.get("/", response_model=List[TaskOut])
def get_tasks(
    status_filter: Optional[str] = None,
    priority_filter: Optional[str] = None,
    date_filter: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    query = db.query(Task).filter(Task.user_id == current_user.id)
    
    # فیلتر وضعیت
    if status_filter in ["todo", "done", "overdue"]:
        query = query.filter(Task.status == status_filter)
    
    # فیلتر اولویت
    if priority_filter in ["low", "medium", "high"]:
        query = query.filter(Task.priority == priority_filter)
    
    # فیلتر تاریخ
    today = date.today()
    if date_filter == "today":
        query = query.filter(Task.due_date == today)
    elif date_filter == "tomorrow":
        from datetime import timedelta
        tomorrow = today + timedelta(days=1)
        query = query.filter(Task.due_date == tomorrow)
    elif date_filter == "week":
        from datetime import timedelta
        end_of_week = today + timedelta(days=7)
        query = query.filter(Task.due_date.between(today, end_of_week))
    elif date_filter == "month":
        query = query.filter(Task.due_date >= today)
    
    tasks = query.order_by(Task.due_date.asc(), Task.created_at.desc()).all()
    return tasks


# ============ دریافت یک تسک ============
@router.get("/{task_id}", response_model=TaskOut)
def get_task(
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
    
    return task


# ============ افزودن تسک جدید ============
@router.post("/", response_model=TaskOut, status_code=status.HTTP_201_CREATED)
def create_task(
    title: str = Query(..., min_length=1, max_length=200),
    description: Optional[str] = None,
    priority: str = "medium",
    due_date: Optional[date] = None,
    xp_reward: int = 10,
    is_repeatable: bool = False,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if priority not in ["low", "medium", "high"]:
        raise HTTPException(status_code=400, detail="اولویت نامعتبر است")
    
    new_task = Task(
        user_id=current_user.id,
        title=title,
        description=description,
        priority=priority,
        due_date=due_date,
        xp_reward=xp_reward,
        is_repeatable=is_repeatable
    )
    
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    
    return new_task


# ============ ویرایش تسک ============
@router.put("/{task_id}", response_model=TaskOut)
def update_task(
    task_id: int,
    title: Optional[str] = Query(None, min_length=1, max_length=200),
    description: Optional[str] = None,
    priority: Optional[str] = None,
    due_date: Optional[date] = None,
    is_repeatable: Optional[bool] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    task = db.query(Task).filter(
        Task.id == task_id,
        Task.user_id == current_user.id
    ).first()
    
    if not task:
        raise HTTPException(status_code=404, detail="تسک پیدا نشد")
    
    if title is not None:
        task.title = title
    if description is not None:
        task.description = description
    if priority is not None:
        if priority not in ["low", "medium", "high"]:
            raise HTTPException(status_code=400, detail="اولویت نامعتبر است")
        task.priority = priority
    if due_date is not None:
        task.due_date = due_date
    if is_repeatable is not None:
        task.is_repeatable = is_repeatable
    
    db.commit()
    db.refresh(task)
    return task


# ============ انجام تسک (Complete) ============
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
    streak = update_streak(current_user, db)
    
    db.commit()
    
    return {
        "message": "تسک با موفقیت انجام شد ✅",
        "xp_gained": xp_result["xp_gained"],
        "current_xp": xp_result["current_xp"],
        "level": xp_result["level"],
        "leveled_up": xp_result["leveled_up"],
        "streak_days": streak
    }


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
    
    return {"message": "تسک با موفقیت حذف شد 🗑️"}


# ═══════════════════════════════════════════
# ============ مدیریت ساب‌تسک‌ها ============
# ═══════════════════════════════════════════

# ============ اضافه کردن ساب‌تسک ============
@router.post("/{task_id}/subtasks", response_model=SubTaskOut, status_code=status.HTTP_201_CREATED)
def add_subtask(
    task_id: int,
    title: str = Query(..., min_length=1, max_length=200),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # چک کن تسک مال این کاربره
    task = db.query(Task).filter(
        Task.id == task_id,
        Task.user_id == current_user.id
    ).first()
    if not task:
        raise HTTPException(status_code=404, detail="تسک پیدا نشد")
    
    subtask = SubTask(
        task_id=task_id,
        title=title
    )
    db.add(subtask)
    db.commit()
    db.refresh(subtask)
    return subtask


# ============ تغییر وضعیت ساب‌تسک (انجام/ناتمام) ============
@router.put("/subtasks/{subtask_id}/toggle")
def toggle_subtask(
    subtask_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    subtask = db.query(SubTask).join(Task).filter(
        SubTask.id == subtask_id,
        Task.user_id == current_user.id
    ).first()
    
    if not subtask:
        raise HTTPException(status_code=404, detail="ساب‌تسک پیدا نشد")
    
    subtask.is_done = not subtask.is_done
    if subtask.is_done:
        subtask.completed_at = datetime.now(timezone.utc)
    else:
        subtask.completed_at = None
    
    db.commit()
    return {"message": "ok", "is_done": subtask.is_done, "subtask_id": subtask.id}


# ============ حذف ساب‌تسک ============
@router.delete("/subtasks/{subtask_id}")
def delete_subtask(
    subtask_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    subtask = db.query(SubTask).join(Task).filter(
        SubTask.id == subtask_id,
        Task.user_id == current_user.id
    ).first()
    
    if not subtask:
        raise HTTPException(status_code=404, detail="ساب‌تسک پیدا نشد")
    
    db.delete(subtask)
    db.commit()
    return {"message": "ساب‌تسک حذف شد"}