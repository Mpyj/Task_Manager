# app/services.py
from sqlalchemy.orm import Session
from app.models import User, Achievement, UserAchievement, DailyChallenge, UserChallenge
from datetime import date, datetime, timezone

# XP مورد نیاز برای هر لول
def xp_for_next_level(level: int) -> int:
    """محاسبه XP مورد نیاز برای لول بعدی"""
    return int(100 * (level ** 1.5))

def add_xp(user: User, amount: int, db: Session) -> dict:
    """اضافه کردن XP به کاربر و بررسی لول‌آپ"""
    user.xp += amount
    
    # بررسی لول‌آپ
    leveled_up = False
    while user.xp >= xp_for_next_level(user.level):
        user.xp -= xp_for_next_level(user.level)
        user.level += 1
        leveled_up = True
    
    # به‌روزرسانی رکورد XP روزانه
    today = date.today()
    if user.last_activity_date == today:
        # محاسبه XP امروز - در عمل باید از دیتابیس کوئری بزنی
        pass
    
    db.commit()
    
    # بررسی دستاوردها
    check_achievements(user, db)
    
    return {
        "xp_gained": amount,
        "current_xp": user.xp,
        "level": user.level,
        "leveled_up": leveled_up
    }

def check_achievements(user: User, db: Session) -> list:
    """بررسی و اعطای دستاوردهای جدید"""
    # تعداد کل تسک‌های انجام شده
    from app.models import Task, TaskStatusEnum
    total_done = db.query(Task).filter(
        Task.user_id == user.id,
        Task.status == TaskStatusEnum.DONE
    ).count()
    
    # پیدا کردن دستاوردهای جدید
    all_achievements = db.query(Achievement).all()
    user_achievements = {ua.achievement_id for ua in user.achievements}
    new_achievements = []
    
    for ach in all_achievements:
        if ach.id in user_achievements:
            continue
        
        unlocked = False
        if ach.condition_type == "tasks_count" and total_done >= ach.condition_value:
            unlocked = True
        elif ach.condition_type == "streak_days" and user.streak_days >= ach.condition_value:
            unlocked = True
        elif ach.condition_type == "level_reach" and user.level >= ach.condition_value:
            unlocked = True
        
        if unlocked:
            ua = UserAchievement(user_id=user.id, achievement_id=ach.id)
            db.add(ua)
            user.xp += ach.xp_reward
            new_achievements.append(ach.name)
    
    if new_achievements:
        db.commit()
    
    return new_achievements

def update_streak(user: User, db: Session):
    """به‌روزرسانی استریک روزانه"""
    today = date.today()
    
    if user.last_activity_date == today:
        return  # امروز فعالیت داشته
    
    yesterday = today.replace(day=today.day - 1) if today.day > 1 else today
    if user.last_activity_date == yesterday:
        user.streak_days += 1
    else:
        user.streak_days = 1
    
    user.last_activity_date = today
    db.commit()
    
    return user.streak_days