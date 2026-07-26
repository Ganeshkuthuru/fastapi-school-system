from jose import jwt
from datetime import datetime, timedelta
from config.settings import settings


SECRET_KEY = settings.SECRET_KEY

ALGORITHM = settings.ALGORITHM


def create_token(data: dict):

    to_encode = data.copy()

    expire = datetime.utcnow() + timedelta(
        minutes=60
    )

    to_encode.update(
        {
            "exp": expire
        }
    )

    token = jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return token