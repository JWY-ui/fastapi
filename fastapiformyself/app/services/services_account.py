
from app.repositories.repository_account import AccountRepository

from app.utils import password as pwd, jwt_helper
from app.utils.jwt_helper import create_access_token,create_refresh_token
class AccountService:
    def __init__(self,repo:AccountRepository):
        self.repo = repo

    #创建用户
    async def create_account(self,username:str,password:str)->None:

        user=  await self.repo.find_by_name(username)
        if user is not None:
            raise ValueError("用户名已存在")
        hash_pwd =pwd.hash_password(password)
        await self.repo.create_account(username,hash_pwd)

    #用户登录
    async def login_account(self,username:str,password:str)->tuple[str,str,dict]:

        user = await self.repo.find_by_name(username)
        if user is None:
            raise ValueError("用户未找到")

        if not pwd.check_password(password,user['password']):
            raise ValueError("密码错误")

        access_token = jwt_helper.create_access_token(user['id'],user['username'])
        refresh_token = jwt_helper.create_refresh_token()

        await  self.repo.update__token(user['id'],access_token,refresh_token)
        return access_token, refresh_token, {
            "id": user["id"], "username": user["username"],
            "avatar_url": user["avatar_url"], "bio": user["bio"],
        }









