from sqlalchemy.orm import Session

from . import models, schemas


# タスク作成
def create_task(db: Session, task: schemas.TaskCreate):

    db_task = models.Task(
        title=task.title,
        description=task.description
    )

    db.add(db_task)

    db.commit()

    db.refresh(db_task)

    return db_task


# タスク一覧取得
def get_tasks(db: Session, status: str = "all"):
    query = db.query(models.Task)

    if status == "completed":
        query = query.filter(models.Task.completed == True)

    elif status == "incomplete":
        query = query.filter(models.Task.completed == False)

    return query.all()

# タスク1件取得
def get_task(db: Session, task_id: int):
    return db.query(models.Task).filter(models.Task.id == task_id).first()


# タスク更新
def update_task(db: Session, task_id: int, task_update: schemas.TaskUpdate):
    db_task = get_task(db, task_id)

    if db_task is None:
        return None

    update_data = task_update.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_task, key, value)

    db.commit()
    db.refresh(db_task)

    return db_task

# タスク削除
def delete_task(db: Session, task_id: int):

    db_task = get_task(db, task_id)

    if db_task is None:
        return None

    db.delete(db_task)

    db.commit()

    return db_task


# 完了・未完了の切り替え
def toggle_task_completed(db: Session, task_id: int):
    db_task = get_task(db, task_id)

    if db_task is None:
        return None

    db_task.completed = not db_task.completed

    db.commit()
    db.refresh(db_task)

    return db_task

