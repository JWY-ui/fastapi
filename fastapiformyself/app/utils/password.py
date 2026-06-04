import bcrypt


# 加密函数
def hash_password(password: str) -> str:
    pwd_bytes = password.encode("utf-8")[:72]
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(pwd_bytes, salt).decode('utf-8')


# 验证密码函数
def check_password(password: str, hashed_password: str) -> bool:
    pwd_bytes = password.encode("utf-8")[:72]
    hashed_pw = hashed_password.encode('utf-8')
    return bcrypt.checkpw(pwd_bytes, hashed_pw)
