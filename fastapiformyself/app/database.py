from sqlalchemy.ext.asyncio import create_async_engine,AsyncSession,async_sessionmaker
from sqlalchemy.orm import DeclarativeBase


from app.config import settings
database_url=(
    f"mysql+asyncmy://{settings.mysql_user}:{settings.mysql_password}"
    f"@{settings.mysql_host}:{settings.mysql_port}/{settings.mysql_db}"
    f"?charset=utf8mb4"
)

engine = create_async_engine(database_url,echo=True,pool_size= 10,max_overflow=10)#创建异步引擎


AsyncSessionLocal = async_sessionmaker(engine,expire_on_commit=False,class_=AsyncSession)#事务

#orm的基类
class BaseModel(DeclarativeBase):
    pass



async def get_db():
    async with AsyncSessionLocal() as conn:
        try:
            yield conn
            await conn.commit()
        except Exception:
            await conn.rollback()
            raise






