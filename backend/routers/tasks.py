import asyncio
from fastapi import APIRouter
from database.db import get_tasks

router = APIRouter()

@router.get("")
async def list_tasks():
    tasks = await get_tasks()
    return {"tasks": tasks}

@router.get("/slow")
async def slow_tasks():
    # Simulates a non-blocking I/O wait
    await asyncio.sleep(0.5)
    tasks = await get_tasks()
    return {
        "message": "Optimized endpoint completed",
        "tasks": tasks
    }