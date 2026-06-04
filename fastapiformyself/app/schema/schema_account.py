from pydantic import BaseModel,Field

class AccountRegisterOrLoginQ(BaseModel):
    username: str =Field(...,min_length=1,max_length=25)
    password: str =Field(...,min_length=6,max_length=72)

class AccountLoginQ(BaseModel):
    username: str
    password: str

class AccountLoginP(BaseModel):
    """登录成功后的响应"""
    token: str
    refresh_token: str
    account_id: int
    username: str
