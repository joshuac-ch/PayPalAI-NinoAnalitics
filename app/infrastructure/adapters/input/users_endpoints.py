from app.infrastructure.adapters.dependencias import adapter_get_user,adapter_save_user
from app.infrastructure.adapters.input.schemas.User import UserModel
from fastapi import APIRouter,Depends


router=APIRouter()

@router.get("/g/id/")
async def find_users_id(id:str,adapter_get_user=Depends(adapter_get_user)):
    try:
        return await adapter_get_user.find_user_id(id)        
    except Exception as e:
        ValueError(f"Ocurrio un error en find_users_id {e}") 

@router.post("/p/")
async def create_user(user:UserModel,adapter_save_user=Depends(adapter_save_user)):
    try:
        return await adapter_save_user.create_user(user)        
    except Exception as e:
        ValueError(f"Ocurrio un error en create_user {e}")         

