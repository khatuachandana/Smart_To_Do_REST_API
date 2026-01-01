from fastapi import APIRouter
from app.database import tasks_collection
from bson import ObjectId

router = APIRouter()

@router.post("/tasks")
def create_task(task: dict):
    tasks_collection.insert_one(task)
    return {"message": "Task created"}

@router.get("/tasks")
def get_tasks():
    tasks = list(tasks_collection.find({}, {"_id": 0}))
    return tasks

@router.put("/tasks/{task_id}")
def update_task(task_id: str, task: dict):
    tasks_collection.update_one(
        {"_id": ObjectId(task_id)},
        {"$set": task}
    )
    return {"message": "Task updated"}

@router.delete("/tasks/{task_id}")
def delete_task(task_id: str):
    tasks_collection.delete_one({"_id": ObjectId(task_id)})
    return {"message": "Task deleted"}
