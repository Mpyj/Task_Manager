# app/seed.py
from app.database import SessionLocal
from app.models import Achievement, DailyChallenge
from datetime import date


def seed_achievements():
    db = SessionLocal()
    
    # چک کن قبلاً اضافه نشده باشن
    existing = db.query(Achievement).count()
    if existing > 0:
        print("⚠️ دستاوردها قبلاً اضافه شدن، رد می‌کنیم...")
        db.close()
        return
    
    achievements = [
        {
            "name": "اولین تسک",
            "description": "اولین تسک خود را با موفقیت انجام بده",
            "icon": "check",
            "xp_reward": 50,
            "condition_type": "tasks_count",
            "condition_value": 1
        },
        {
            "name": "۷ روز پیاپی",
            "description": "به مدت ۷ روز متوالی تسک‌هایت را کامل کن",
            "icon": "calendar",
            "xp_reward": 100,
            "condition_type": "streak_days",
            "condition_value": 7
        },
        {
            "name": "۳۰ روز پیاپی",
            "description": "یک ماه کامل بدون وقفه تسک انجام بده",
            "icon": "fire",
            "xp_reward": 500,
            "condition_type": "streak_days",
            "condition_value": 30
        },
        {
            "name": "۱۰۰ تسک انجام شده",
            "description": "در مجموع ۱۰۰ تسک را تکمیل کن",
            "icon": "star",
            "xp_reward": 300,
            "condition_type": "tasks_count",
            "condition_value": 100
        },
        {
            "name": "لول ۱۰ شدن",
            "description": "به سطح ۱۰ در بازی برس",
            "icon": "shield",
            "xp_reward": 200,
            "condition_type": "level_reach",
            "condition_value": 10
        },
        {
            "name": "انجام ۵ تسک سخت",
            "description": "۵ تسک با اولویت بالا را کامل کن",
            "icon": "bolt",
            "xp_reward": 150,
            "condition_type": "tasks_count",
            "condition_value": 5
        }
    ]
    
    for ach_data in achievements:
        ach = Achievement(**ach_data)
        db.add(ach)
    
    db.commit()
    print(f"✅ {len(achievements)} دستاورد با موفقیت اضافه شد!")


def seed_daily_challenge():
    db = SessionLocal()
    
    today = date.today()
    existing = db.query(DailyChallenge).filter(DailyChallenge.date == today).first()
    if existing:
        print("⚠️ چالش امروز قبلاً اضافه شده...")
        db.close()
        return
    
    challenge = DailyChallenge(
        title="امروز ۳ تا تسک انجام بده 💪",
        description="برای گرفتن جایزه ویژه، امروز ۳ تسک رو کامل کن",
        target_count=3,
        xp_reward=100,
        coin_reward=50,
        date=today
    )
    
    db.add(challenge)
    db.commit()
    print("✅ چالش روزانه با موفقیت اضافه شد!")
    db.close()


if __name__ == "__main__":
    print("🌱 شروع seed کردن دیتابیس...")
    seed_achievements()
    seed_daily_challenge()
    print("🎉 همه چیز تموم شد!")