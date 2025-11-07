from fastapi import APIRouter,HTTPException,status
from models.users_model import UserSignup,Userlogin
from services.auth_services import signup_user,login_user

router  =  APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/signup",status_code=status.HTTP_201_CREATED)
async def signup(user: UserSignup):
    try:
        return await signup_user(user)
        
    except Exception as e:
        raise HTTPException(status_code=500,detail=str(e))
    
    
@router.post("/login",status_code=status.HTTP_200_OK)
async def login(user:Userlogin):
    try:
        return await login_user(user)
        
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
