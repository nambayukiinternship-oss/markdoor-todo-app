from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, SessionLocal
from . import models, schemas, crud

# テーブル作成
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# DBセッション取得
def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


@app.get("/")
def root():
    return {"message": "Todo API is running"}


# タスク作成API
@app.post("/tasks", response_model=schemas.TaskResponse)
def create_task(
    task: schemas.TaskCreate,
    db: Session = Depends(get_db)
):

    return crud.create_task(db, task)

# タスク一覧取得API
@app.get("/tasks", response_model=list[schemas.TaskResponse])
def read_tasks(
    status: str = "all",
    db: Session = Depends(get_db)
):
    return crud.get_tasks(db, status)

# タスク更新API
@app.put("/tasks/{task_id}", response_model=schemas.TaskResponse)
def update_task(
    task_id: int,
    task_update: schemas.TaskUpdate,
    db: Session = Depends(get_db)
):
    db_task = crud.update_task(db, task_id, task_update)

    if db_task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    return db_task


# タスク削除API
@app.delete("/tasks/{task_id}")
def delete_task(
    task_id: int,
    db: Session = Depends(get_db)
):

    db_task = crud.delete_task(db, task_id)

    if db_task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return {"message": "Task deleted successfully"}


# 完了・未完了切り替えAPI
@app.patch("/tasks/{task_id}/toggle", response_model=schemas.TaskResponse)
def toggle_task_completed(
    task_id: int,
    db: Session = Depends(get_db)
):
    db_task = crud.toggle_task_completed(db, task_id)

    if db_task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return db_task


