from fastapi import APIRouter

router = APIRouter()


@router.get("/")
async def router_():
    return {"message": " users endpoint"}
