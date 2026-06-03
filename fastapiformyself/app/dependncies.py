from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db

from fastapi import Depends, HTTPException

from app.repositories.repository_account import AccountRepository
from app.services.services_account import AccountService

def get_account_repository(db: AsyncSession = Depends(get_db))->AccountRepository:
    return  AccountRepository(db)



def get_account_service( repo: AccountRepository = Depends(get_account_repository)) -> AccountService:
    return AccountService(repo)


