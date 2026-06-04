import secrets
from datetime import datetime, timedelta

from jose import JWTError, jwt

from app.config import settings

# Access Token 过期时间（分钟）
ACCESS_TOKEN_EXPIRE_MINUTES = 15
#生成access_token
def create_access_token(account_id:int,username:str)->str:
    now = datetime.utcnow()
    payload = {
        "account_id": account_id,
        "username": username,
        "exp": now + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),
        "iat": now,
        "nbf": now,
    }
    return jwt.encode(payload, settings.jwt_secret, algorithm="HS256")

#生成refresh_token
def create_refresh_token()->str:
    return secrets.token_hex(32)

#解码加验码
def decode_access_token(token:str)->dict:
    payload = jwt.decode(token, settings.jwt_secret, algorithms=["HS256"])
    return {
        "account_id": payload["account_id"],
        "username": payload["username"],
    }

def decode_access_skip_expire(token:str)->dict:
    payload = jwt.decode(token, settings.jwt_secret, algorithms=["HS256"],
                         options={"verify_exp": False})
    return {
        "account_id": payload["account_id"],
        "username": payload["username"],
    }