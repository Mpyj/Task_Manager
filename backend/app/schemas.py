# اضافه کردن به app/schemas.py
from enum import Enum
from datetime import date

# ============ Enums ============
class PriorityEnum(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

# ============ تسک‌ها ============
class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = None
    priority: PriorityEnum = PriorityEnum.MEDIUM
    due_date: Optional[date] = None
    xp_reward: int = Field(default=10, ge=1, le=100)
    is_repeatable: bool = False
    repeat_interval: Optional[str] = None

class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = None
    priority: Optional[PriorityEnum] = None
    due_date: Optional[date] = None
    is_repeatable: Optional[bool] = None

class TaskOut(BaseModel):
    id: int
    user_id: int
    title: str
    description: Optional[str]
    priority: PriorityEnum
    status: str
    due_date: Optional[date]
    created_at: datetime
    completed_at: Optional[datetime]
    xp_reward: int
    is_repeatable: bool
    repeat_interval: Optional[str]

    model_config = {"from_attributes": True}

# ============ دستاوردها ============
class AchievementOut(BaseModel):
    id: int
    name: str
    description: str
    icon: str
    xp_reward: int
    unlocked: bool = False
    unlocked_at: Optional[datetime] = None

    model_config = {"from_attributes": True}

# ============ چالش‌ها ============
class ChallengeCreate(BaseModel):
    title: str
    description: Optional[str] = None
    target_count: int = Field(..., ge=1)
    xp_reward: int = 100
    coin_reward: int = 50

class ChallengeOut(BaseModel):
    id: int
    title: str
    description: Optional[str]
    target_count: int
    xp_reward: int
    coin_reward: int
    date: date
    progress: int = 0
    completed: bool = False

    model_config = {"from_attributes": True}

# ============ آمار کاربر ============
class UserStats(BaseModel):
    total_tasks_done: int
    highest_xp_day: int
    streak_days: int
    total_xp: int
    level: int
    coins: int
    join_date: datetime