from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer,HTTPAuthorizationCredentials
from jose import jwt
from sqlalchemy.orm import Session
from database import get_db
from models.user import UserDB
from config.settings import settings


SECRET_KEY = settings.SECRET_KEY

ALGORITHM = settings.ALGORITHM


oauth2_scheme = HTTPBearer()


def get_current_user(
        credentials: HTTPAuthorizationCredentials = Depends(oauth2_scheme),
        db: Session = Depends(get_db)
):

    token = credentials.credentials

    try:

        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        username: str = payload.get(
            "username"
        )

        if username is None:
            raise HTTPException(
                status_code=401,
                detail="token无效"
            )

        user = db.query(
            UserDB
        ).filter(
            UserDB.username == username
        ).first()

        if user is None:
            raise HTTPException(
                status_code=401,
                detail="用户不存在"
            )

        return user

    except jwt.JWTError:

        raise HTTPException(
            status_code=401,
            detail="token验证失败"
        )


def require_admin(
    current_user=Depends(get_current_user)
):

    if current_user.role != "admin":

        raise HTTPException(
            status_code=403,
            detail="没有管理员权限"
        )

    return current_user