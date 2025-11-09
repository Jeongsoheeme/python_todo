from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime
from .database import Base

class TodoBase(BaseModel):
  title: str = Field(..., min_length=1, max_length=100, description="할 일 제목")
  description: Optional[str] = Field(None, max_length=500, description="할 일 설명")
  completed: bool = Field(default=False, description="할 일 완료 여부")

class TodoCreate(TodoBase):
  pass

class TodoUpdate(BaseModel):
  title: Optional[str] = Field(None, min_length=1, max_length=100)
  description: Optional[str] = Field(None, max_length=500)
  completed: Optional[bool] = None

class TodoResponse(TodoBase):
  id: int = Field(..., description="Todo Id")
  created_at: datetime
  updated_at: datetime

  model_config = ConfigDict(
    from_attributes=True,
    json_schema_extra = {
      "example": {
          "id": 1,
          "title": "FastAPI 공부하기",
          "description": "FastAPI 기초 개념 학습",
          "completed": False,
          "created_at": "2025-01-01T00:00:00",
          "updated_at": "2025-01-01T00:00:00",
      }
    }
  )
  
class TodoDB(Base):
  __tablename__ = "todos"
  id = Column(Integer, primary_key=True, index=True)
  title = Column(String(100), nullable=False, index=True)
  description = Column(String(500))
  completed = Column(Boolean, default=False)
  created_at = Column(DateTime, default=datetime.utcnow)
  updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
