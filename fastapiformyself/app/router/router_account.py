from fastapi import APIRouter, Depends, HTTPException
from app.dependncies import get_account_service
from app.schema.schema_account import AccountRegisterOrLoginQ
from app.services.services_account import AccountService

public_router=APIRouter()

@public_router.post("/register")
async def register_account(
        req : AccountRegisterOrLoginQ,
        service: AccountService = Depends(get_account_service),
):
    try:
        await service.create_account(req.username, req.password)
    except Exception as err:
        raise HTTPException(status_code=400, detail=str(err))
    return {"message": "Account created successfully"}

@public_router.post("/login")
async def login_account(
        req :AccountRegisterOrLoginQ,
        service: AccountService = Depends(get_account_service),
):
    try:
        await service