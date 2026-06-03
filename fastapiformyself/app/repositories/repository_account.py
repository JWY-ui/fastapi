from sqlalchemy import select ,update
from sqlalchemy.ext.asyncio import AsyncSession
from app.Model.model_account import Account


class AccountRepository:

    def __init__(self,db:AsyncSession):
        self.db = db

    #创建用户
    async def create_account(self,username:str,password:str)->None:
        account = Account(username=username,password=password)
        self.db.add(account)

    #查找用户
    async def find_by_name(self,username:str)->Account | None:
        stmt=select(Account).where(Account.username==username)
        result= await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def find_by_id(self,account_id:int)->Account|None:
        stmt=select(Account).where(Account.id==account_id)
        result= await self.db.execute(stmt)
        return result.scalar_one_or_none()
    #验证密码相等
    async def check_password(self,username:str)->bool:
        stmt=select(Account).where(Account.username==username)
        result= await self.db.execute(stmt)
        if result.scalar_one_or_none :
            return True
        return False



    #写入双token
    async def update_token(self,account_id:int,token:str,refresh:str)->None:
        stmt=update(Account).where(Account.id==account_id).values(token=token,refresh=refresh)
        await self.db.execute(stmt)