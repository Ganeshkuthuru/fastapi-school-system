from models.user import UserDB
from utils.security import hash_password,verify_password
from utils.logger import logger


def register(
        db,
        user
):

    exist_user = db.query(
        UserDB
    ).filter(
        UserDB.username == user.username
    ).first()

    if exist_user:
        logger.warning(
            f"注册失败，用户名已存在:{user.username}"
        )

        return None

    db_user = UserDB(

        username=user.username,

        password=hash_password(user.password),

        role="user"
    )

    db.add(db_user)

    db.commit()

    db.refresh(db_user)

    logger.info(
        f"用户注册成功:{user.username}"
    )

    return db_user


def login(
        db,
        username,
        password
):

    db_user = db.query(
        UserDB
    ).filter(
        UserDB.username == username
    ).first()

    if not db_user:

        logger.warning(
            f"登录失败，用户不存在:{username}"
        )

        return None

    if not verify_password(
        password,
        db_user.password
    ):

        logger.warning(
            f"登录失败，密码错误:{username}"
        )

        return None

    logger.info(
        f"用户登录成功:{username}"
    )

    return db_user


def get_user_list(db):

    return db.query(
        UserDB
    ).all()


def update_user_role(
        db,
        user_id,
        role
):

    user = db.query(
        UserDB
    ).filter(
        UserDB.id == user_id
    ).first()

    if not user:
        return None

    user.role = role

    db.commit()

    db.refresh(user)

    return user


def delete_user(
        db,
        user_id
):

    user = db.query(
        UserDB
    ).filter(
        UserDB.id == user_id
    ).first()

    if not user:
        return False

    db.delete(user)

    db.commit()

    return True