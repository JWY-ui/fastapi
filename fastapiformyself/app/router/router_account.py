from fastapi import APIRouter, Depends, HTTPException
from app.dependncies import get_account_service
from app.schema.schema_account import AccountRegisterOrLoginQ, AccountLoginQ, AccountLoginP
from app.services.services_account import AccountService

public_router=APIRouter()

@public_router.post("/register")
async def register_account(
        req : AccountRegisterOrLoginQ,
        service: AccountService = Depends(get_account_service),
):
    try:
        await service.create_account(req.username, req.password)
    except ValueError as err:
        raise HTTPException(status_code=409, detail=str(err))
    return {"message": "Account created successfully"}

@public_router.post("/login", response_model=AccountLoginP)
async def login_account(
        req: AccountLoginQ,
        service: AccountService = Depends(get_account_service),
):
    try:
        token, refresh_token, user = await service.login_account(req.username, req.password)
    except ValueError as err:
        raise HTTPException(status_code=500, detail=str(err))
    return AccountLoginP(
        token=token, refresh_token=refresh_token,
        account_id=user["id"], username=user["username"],
    )