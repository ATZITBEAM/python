from controllers.user_controller import register_user, login_user
from fastapi import  APIRouter
from pydantic import BaseModel

router = APIRouter()

class RegisterRequest(BaseModel):
	email: str
	password: str

@router.post("/register")
async def register(request: RegisterRequest):
	result = register_user(request.email, request.password)
	return result

@router.post("/login")
async def login(request: RegisterRequest):
    # For simplicity, we're using the same request model for login
    result = login_user(request.email, request.password)
    return result