from redis.asyncio import Redis
from redis.exceptions import RedisError

from app.config import settings



class RedisClient:
    def __init__(self):
        self._redis : Redis | None = None
        self._available : bool = False

    @property
    def available(self) -> bool:
        return self._available


    async def connect(self) -> None:


        try:
            self._redis = Redis(
                host=settings.REDIS_HOST,
                port=settings.REDIS_PORT,
                password=settings.REDIS_PASSWORD,
                db=settings.REDIS_DB,
                socket_timeout=settings.REDIS_SOCKET_TIMEOUT
            )
            await self._redis.ping()
            self._available = True
        except (RedisError,OSError) :
            self._available = False
            self._redis = None


    async def close(self):
        if self._redis:
            await self._redis.close()
            self._available = False

    async def get(self,key:str) -> str|None:
        # get取缓存
        if not self._available:
            return None
        try:
            val = self._redis.get(key)
            if val:
                return val.decode('utf-8')
            else:
                return None
        except RedisError:
            return None
    #写入缓存
    async def set(self,key:str,val:str,ex: int =3600,nx:bool = False)->bool:
        if not self._available:
            return False
        try:
            return bool(await self._redis.set(key,val,ex=ex,nx=nx))
        except RedisError:
            return False
    #删除缓存
    async def delete(self,*keys:str)->int:
        if not self._available:
            return 0
        try:
            return await self._redis.delete(*keys)
        except RedisError:
            return 0


    def key(self, fmt: str, *args) -> str:
        """
        格式化 Redis key。

        用法：
          redis_client.key("account:%d", account_id)    → "account:123"
          redis_client.key("refresh:%s", token)          → "refresh:abc123..."
          redis_client.key("feed:listByFollowing:limit=%d:accountID=%d:before=%d", 10, 5, 0)

        为什么不用 f-string？
          key() 方法可以统一加前缀（如 dev://prod/ 环境隔离）。
        """
        return fmt % args


redis_client = RedisClient()