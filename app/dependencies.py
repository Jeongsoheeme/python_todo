from typing import Dict, List
from fastapi import HTTPException, status

fake_db: Dict[int, dict] = {}
next_id: int = 1

def get_todo_storage() -> Dict[int, dict]:
    return fake_db

def get_todo_by_id(todo_id: int, db: Dict[int, dict]) -> dict:
    todo = db.get(todo_id)
    if not todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"ID {todo_id}인 TODO를 찾을 수 없습니다."
        )
    return todo


def get_next_id() -> int:
    global next_id
    current_id = next_id
    next_id += 1
    return 
    