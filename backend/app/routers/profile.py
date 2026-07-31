# app/routers/profile.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime, date

from app.database import get_db
from app.models import User, Task, TaskStatusEnum, Achievement, UserAchievement
from app.utils import get_current_user

router = APIRouter(prefix="/profile", tags=["Profile & Achievements"])


# ============ آمار کاربر ============
@router.get("/stats")
def get_stats(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    total_tasks = db.query(Task).filter(Task.user_id == current_user.id).count()
    total_done = db.query(Task).filter(
        Task.user_id == current_user.id,
        Task.status == TaskStatusEnum.DONE
    ).count()
    total_todo = db.query(Task).filter(
        Task.user_id == current_user.id,
        Task.status == TaskStatusEnum.TODO
    ).count()

    # محاسبه XP لازم برای لول بعدی
    from app.services import xp_for_next_level
    xp_needed = xp_for_next_level(current_user.level)

    # تعداد دستاوردهای باز شده
    achievements_unlocked = db.query(UserAchievement).filter(
        UserAchievement.user_id == current_user.id
    ).count()
    total_achievements = db.query(Achievement).count()

    return {
        "username": current_user.username,
        "full_name": current_user.full_name,
        "level": current_user.level,
        "xp": current_user.xp,
        "xp_needed": xp_needed,
        "coins": current_user.coins,
        "streak_days": current_user.streak_days,
        "total_tasks": total_tasks,
        "tasks_done": total_done,
        "tasks_todo": total_todo,
        "achievements_unlocked": achievements_unlocked,
        "total_achievements": total_achievements,
        "highest_xp_day": current_user.highest_xp_day,
        "joined_date": current_user.created_at
    }


# ============ لیست همه دستاوردها (با وضعیت کاربر) ============
@router.get("/achievements")
def get_achievements(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    all_achievements = db.query(Achievement).all()
    user_achievements = {
        ua.achievement_id: ua.unlocked_at
        for ua in db.query(UserAchievement).filter(
            UserAchievement.user_id == current_user.id
        ).all()
    }

    result = []
    for ach in all_achievements:
        is_unlocked = ach.id in user_achievements
        result.append({
            "id": ach.id,
            "name": ach.name,
            "description": ach.description,
            "icon": ach.icon,
            "xp_reward": ach.xp_reward,
            "condition_type": ach.condition_type,
            "condition_value": ach.condition_value,
            "unlocked": is_unlocked,
            "unlocked_at": user_achievements.get(ach.id) if is_unlocked else None
        })

    return result


# ============ تاریخچه تسک‌های انجام شده ============
@router.get("/history")
def get_history(
    month: int = None,
    year: int = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    query = db.query(Task).filter(
        Task.user_id == current_user.id,
        Task.status == TaskStatusEnum.DONE
    )

    if month and year:
        query = query.filter(
            Task.completed_at >= datetime(year, month, 1),
            Task.completed_at < datetime(year, month + 1, 1) if month < 12 else datetime(year + 1, 1, 1)
        )

    tasks = query.order_by(Task.completed_at.desc()).all()

    return [
        {
            "id": t.id,
            "title": t.title,
            "priority": t.priority,
            "completed_at": t.completed_at,
            "xp_reward": t.xp_reward
        }
        for t in tasks
    ]