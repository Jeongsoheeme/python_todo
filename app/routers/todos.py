from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from app.models import TodoCreate, TodoUpdate, TodoResponse, TodoDB
from sqlalchemy.orm import Session
from app.database import get_db

router = APIRouter(
  prefix="/todos",
  tags=["todos"],
)

@router.get("/", response_model=List[TodoResponse])
def list_todos(db: Session = Depends(get_db)):
  return db.query(TodoDB).all()

@router.get("/{todo_id}", response_model=TodoResponse)
def get_todo(
    todo_id: int,
    db: Session = Depends(get_db)
):
    db_todo = db.query(TodoDB).filter(TodoDB.id == todo_id).first()
    if not db_todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return db_todo

@router.post(
    "/",
    response_model=TodoResponse,
    status_code=status.HTTP_201_CREATED
)
def create_todo(
    todo: TodoCreate,
    db: Session = Depends(get_db)
):
    # new_id = get_next_id()
    # new_todo = {
    #     "id": new_id,
    #     **todo.model_dump()
    # }
    # db[new_id] = new_todo
    # return new_todo
    db_todo = TodoDB(**todo.model_dump())

    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)

    return db_todo


@router.put("/{todo_id}", response_model=TodoResponse)
def update_todo(
    todo_id: int,
    todo_update: TodoUpdate,
    db: Session = Depends(get_db)
):
    db_todo = db.query(TodoDB).filter(TodoDB.id == todo_id).first()
    if not db_todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    
    update_data = todo_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_todo, key, value)
    
    db.commit()
    db.refresh(db_todo)
    return db_todo


@router.delete("/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(
    todo_id: int,
    db: Session = Depends(get_db)
):
    db_todo = db.query(TodoDB).filter(TodoDB.id == todo_id).first()
    if not db_todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    
    db.delete(db_todo)
    db.commit()
    return None
