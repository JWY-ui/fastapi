from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    mysql_host: str = 'localhost'
    mysql_port: int = 3306
    mysql_user: str = 'root'
    mysql_password: str = '123456'
    mysql_db: str = 'redis'
    jwt_secret: str = "change-me-to-a-random-string"
    REDIS_HOST: str = 'localhost'
    REDIS_PORT: int = 6379
    REDIS_PASSWORD: str | None = None
    REDIS_DB: int = 0
    REDIS_SOCKET_TIMEOUT: int = 5


settings = Settings()