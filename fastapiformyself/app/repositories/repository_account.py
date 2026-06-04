from sqlalchemy import select ,update
from sqlalchemy.ext.asyncio import AsyncSession

from app.Model.model_account import Account
from app.utils.redis_client import redis_client

CACHE_TTL = 86400
REVOKED_TTL = 60
REFRESH_TTL = 7 * 86400


def _to_dict(row: Account) -> dict:
    """Model → dict，上层永远看不到 SQLAlchemy 对象"""
    return {
        "id": row.id,
        "username": row.username,
        "password": row.password,
        "token": row.token,
        "refresh_token": row.refresh_token,
        "avatar_url": row.avatar_url,
        "bio": row.bio,
    }

class AccountRepository:

    def __init__(self,db:AsyncSession):
        self.db = db

    #创建用户
    async def create_account(self,username:str,password_hash:str)->None:
        account = Account(username=username,password=password_hash)
        self.db.add(account)

    #查找用户
    async def find_by_name(self,username:str)->dict | None:
        stmt=select(Account).where(Account.username==username)
        result= await self.db.execute(stmt)
        row = result.scalar_one_or_none()
        return _to_dict(row) if row else None

    async def find_by_id(self,account_id:int)->dict|None:
        stmt=select(Account).where(Account.id==account_id)
        result= await self.db.execute(stmt)
        row = result.scalar_one_or_none()
        return _to_dict(row) if row else None



    #token缓存
    async def get_token_cache(self,account_id:int)->str|None:
        #先去redis找
        if redis_client.available:
            cache=await redis_client.get(
                redis_client.key("account:%d",account_id)
            )
            if cache is not None:
                return cache
        #找不到再去mysql找
        user=await self.find_by_id(account_id)
        #如果名字为空也写入防止缓存击穿
        if user is None:
            if redis_client.available:
                await redis_client.set(
                    redis_client.key("account:%d",account_id),
                    "REVOKED",ex =REVOKED_TTL
                )
            return None
        #再写入
        if redis_client.available:
            token=user["token"]
            await redis_client.set(
                redis_client.key("account:%d",account_id),
                user["token"],
                ex =CACHE_TTL
            )
        #返回token
        return user["token"]

    #加入access_token缓存
    async def set_token_cache(self,account_id:int,token:str)->None:
        print(f"DEBUG set_token_cache: available={redis_client.available}, key=account:{account_id}")
        if redis_client.available:
            ok = await redis_client.set(
                redis_client.key("account:%d", account_id),
                token, ex=CACHE_TTL
            )
            print(f"DEBUG set result: {ok}")

    #删除缓存-----攻击者拿旧 Token 请求 → Redis 查不到 → 穿透到 MySQL----所以使用set
    async def revoke_token_cache(self,account_id:int)->None:

        if redis_client.available:

            await redis_client.set(
                redis_client.key("account:%d",account_id),
                "REVOKED",ex =REVOKED_TTL
            )

    #写入refresh_token缓存
    async def set_refresh_token_cache(self,account_id:int,refresh_token:str)->None:

        if redis_client.available:
            await redis_client.set(
                redis_client.key("account:%d:refresh",account_id),
                refresh_token, ex=REFRESH_TTL
            )
            await redis_client.set(
                redis_client.key("refresh:%s", refresh_token),
                str(account_id),ex =REFRESH_TTL
            )


    async def update__token(self,account_id:int,token:str,refresh_token:str)->None:
        stmt=update(Account).where(Account.id==account_id).values(token=token,refresh_token=refresh_token)
        await self.db.execute(stmt)
        await self.set_token_cache(account_id,token)
        await self.set_refresh_token_cache(account_id,refresh_token)



