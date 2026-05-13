from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

# タスク作成用
class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1)
    description: Optional[str] = None


# タスク更新用
class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1)
    description: Optional[str] = None
    completed: Optional[bool] = None

# APIレスポンス用
class TaskResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    completed: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True