from fastapi import FastAPI
from app.routes import tasks, user, wheel_category, score_category
from app.db import init_db
from app.models import Task, User, WheelCategory, ScoreCategory  # Импорт моделей для создания таблиц

#from . import wheel
from sqlmodel import SQLModel
#from .db import engine

app = FastAPI(title="Wheel of life")

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.on_event("startup")
async def on_startup():
    await init_db()

app.include_router(user.router, prefix="/users", tags=["Users"])
app.include_router(wheel_category.router, prefix="/wheel-categories", tags=["Wheel-categories"])
app.include_router(score_category.router, prefix="/score-categories", tags=["Score-categories"])
app.include_router(tasks.router, prefix="/tasks", tags=["Tasks"])


"""
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app,reload=True, host="0.0.0.0", port=8000)
"""
