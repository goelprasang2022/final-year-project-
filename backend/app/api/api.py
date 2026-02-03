from fastapi import APIRouter
from app.api.endpoints import auth

api_router = APIRouter()
api_router.include_router(auth.router, tags=["login"])
from app.api.endpoints import proctoring
api_router.include_router(proctoring.router, prefix="/proctoring", tags=["proctoring"])
# api_router.include_router(users.router, prefix="/users", tags=["users"])
