from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.repositories.repository_account import AccountRepository
from app.utils import jwt_helper
# HTTPBearer 会自动解析 Authorization header，提取 Bearer token
# auto_error=False 表示没有 header 时不报错，返回 None（给 SoftJWTAuth 用）
security = HTTPBearer(auto_error=False)
#软鉴权
async def get_optional_user(
        credentials: HTTPAuthorizationCredentials | None = Depends(security),
        db: AsyncSession = Depends(get_db),
) -> dict|None:
    if credentials is None:
        return None
    token_string = credentials.credentials

    try:
        payload=jwt_helper.decode_access_token(token_string)
    except jwt_helper.JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="无效身份令牌",
                            )
    account_id=payload["account_id"]
    repo= AccountRepository(db)
    account =await  repo.find_by_id(account_id)
    if account is None or account.token != token_string:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="登录状态已过期"
        )
    return {"account_id":account_id,"username":account["username"]}#返回id和名字

#强鉴权
async def get_current_user(
        credentials: HTTPAuthorizationCredentials | None = Depends(security),
        db: AsyncSession = Depends(get_db),
)->dict:
    if credentials is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="未提供认证令牌"
        )

    token_string = credentials.credentials
    try:
        payload = jwt_helper.decode_access_token(token_string)
    except jwt_helper.JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="无效身份令牌",
        )
    account_id = payload["account_id"]
    repo = AccountRepository(db)
    account = await  repo.find_by_id(account_id)
    if account is None or account.token != token_string:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="登录状态已过期"
        )
    return {"account_id": account_id, "username": account["username"]}  # 返回id和名字