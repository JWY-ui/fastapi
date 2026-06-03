
from app.repositories.repository_account import AccountRepository

from app.utils.password import hash_password
from app.utils.jwt_helper import create_access_token,create_refresh_token
class AccountService:
    def __init__(self,repo:AccountRepository):
        self.repo = repo

    #创建用户
    async def create_account(self,username:str,password:str):

        user=  await self.repo.find_by_name(username)
        if user is not None:
            raise ValueError("用户名已存在")
        hash_pwd =hash_password(password)
        await self.repo.create_account(username,hash_pwd)

    #用户登录
    async def login_account(self,username:str,password:str):

        check = await self.repo.check_password(username)
        if not check:
            raise ValueError("密码错误")









