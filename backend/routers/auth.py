from fastapi import APIRouter

router = APIRouter()

@router.get("/status")
async def auth_status():
    return {"message": "Authentication router is working"}