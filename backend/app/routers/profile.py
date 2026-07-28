# app/routers/profile.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User, Task, TaskStatusEnum
from app.utils import get_current_user
from app.schemas import UserStats, AchievementOut
from typing import List

router = APIRouter(prefix="/profile", tags=["Profile"])

@router.get("/stats", response_model=UserStats)
def get_stats(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    total_done = db.query(Task).filter(
        Task.user_id == current_user.id,
        Task.status == TaskStatusEnum.DONE
    ).count()
    
    return {
        "total_tasks_done": total_done,
        "highest_xp_day": current_user.highest_xp_day,
        "streak_days": current_user.streak_days,
        "total_xp": current_user.xp,
        "level": current_user.level,
        "coins": current_user.coins,
        "join_date": current_user.created_at
    }

@router.get("/achievements", response_model=List[AchievementOut])
def get_achievements(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    from app.models import Achievement, UserAchievement
    
    all_achievements = db.query(Achievement).all()
    user_achievements = {
        ua.achievement_id: ua.unlocked_at 
        for ua in current_user.achievements
    }
    
    return [
        AchievementOut(
            id=a.id,
            name=a.name,
            description=a.description,
            icon=a.icon,
            xp_reward=a.xp_reward,
            unlocked=a.id in user_achievements,
            unlocked_at=user_achievements.get(a.id)
        )
        for a in all_achievements
    ]