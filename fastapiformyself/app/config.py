from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    mysql_host: str = 'localhost'
    mysql_port: int = 3306
    mysql_user: str = 'root'
    mysql_password: str = '123456'
    mysql_db: str = 'MySystem'


settings = Settings()