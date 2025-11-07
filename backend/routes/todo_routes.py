from fastapi import APIRouter, HTTPException, status, Depends
from models.todos_model import Todo
from services.todo_services import (
    add_todo_services,
    get_all_todos_service,
    get_single_todo_service,
    update_todo_service,
    delete_todo_service
)
from utils.jwt_handler import verify_access_token  


router = APIRouter(prefix="/todos", tags=["Todos"])


# Create Todo (Protected)
@router.post("/add-todo", status_code=status.HTTP_201_CREATED)
async def add_Todo(todo: Todo, user=Depends(verify_access_token)):
    try:
        print("User Authenticated:", user["sub"])
        result = await add_todo_services(todo)
        return {"message": "Todo added successfully", "user": user["sub"], "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# Get All Todos (Protected)
@router.get("/todo-list", status_code=status.HTTP_200_OK)
async def get_all_todos(user=Depends(verify_access_token)):
    try:
        print("User:", user["sub"])
        todos = await get_all_todos_service()
        return {"todos": todos, "requested_by": user["sub"]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# Get Single Todo (Protected)
@router.get("/{id}", status_code=status.HTTP_200_OK)
async def get_single_todo(id: str, user=Depends(verify_access_token)):
    try:
        print("User:", user["sub"])
        return await get_single_todo_service(id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# Update Todo (Protected)
@router.put("/{id}")
async def update(id: str, todo: Todo, user=Depends(verify_access_token)):
    try:
        print("User:", user["sub"])
        return await update_todo_service(id, todo)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


#  Delete Todo (Protected)
@router.delete("/{id}")
async def delete(id: str, user=Depends(verify_access_token)):
    try:
        print("User:", user["sub"])
        return await delete_todo_service(id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
