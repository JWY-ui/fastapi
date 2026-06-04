from fastapi import FastAPI,Depends
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import aiomysql
from app.database import engine, BaseModel

from app.utils.redis_client import redis_client
from app.router.router_account import public_router as account_public_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    # 建表
    async with engine.begin() as conn:
        await conn.run_sync(BaseModel.metadata.create_all)

    # 连 Redis
    await redis_client.connect()
    if redis_client.available:
        print("✅ Redis 已连接")
    else:
        print("⚠️ Redis 未连接，降级运行")

    yield

    # 清理
    await redis_client.close()
    await engine.dispose()

app = FastAPI(
    title="我的用户界面",
    lifespan=lifespan
)

app.include_router(account_public_router, prefix="/account", tags=["1. 用户"])





