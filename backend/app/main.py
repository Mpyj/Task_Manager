from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.routers import auth
from app.routers import auth, tasks
from app.routers import auth, tasks, profile
from fastapi.staticfiles import StaticFiles




app = FastAPI(
    title="Task Manager API",
    description="API for managing tasks with gamification system",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ساخت جداول
@app.on_event("startup")
async def startup():
    try:
        Base.metadata.create_all(bind=engine)
        print("✅ جداول دیتابیس با موفقیت ساخته شدند")
    except Exception as e:
        print(f"❌ خطا در ساخت جداول: {e}")

app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")
# روت‌ها
app.include_router(auth.router)

@app.get("/")
def root():
    return {"message": "Task Manager API", "version": "1.0.0"}

@app.get("/health")
def health():
    return {"status": "ok"}
# ============ ثبت روت‌ها ============
app.include_router(auth.router)
app.include_router(tasks.router)
app.include_router(auth.router)
app.include_router(tasks.router)
app.include_router(profile.router)