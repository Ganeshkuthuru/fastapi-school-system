from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from utils.jwt import create_token
from utils.response import success,error
from utils.auth import get_current_user,require_admin
from database import get_db
from fastapi.security import OAuth2PasswordRequestForm
from schemas.user import UserCreate,UserLogin,UserResponse,UserRoleUpdate
from services.user_service import register,login,get_user_list,update_user_role,delete_user
from typing import List

router = APIRouter(

    tags=[
        "用户管理"
    ]

)


@router.post(
    "/register",
    summary="用户注册",
    description="创建新的系统用户账号"
)
def register_api(
        user:UserCreate,
        db:Session = Depends(get_db)
):

    result = register(
        db,
        user
    )

    if not result:
        raise HTTPException(
            status_code=400,
            detail="用户名已经存在"
        )

    data = {
        "id": result.id,
        "username": result.username,
        "role": result.role
    }

    return success(
        data,
        "注册成功"
    )


@router.post(
    "/login",
    summary="用户登录",
    description="登录成功后返回JWT Token，用于访问受保护接口"
)
def login_api(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):

    db_user = login(
        db,
        form_data.username,
        form_data.password
    )

    if not db_user:
        return {
            "message":"用户名或密码错误"
        }

    token = create_token(
        {
            "username":db_user.username,
            "role": db_user.role
        }
    )

    return {
        "access_token":token,
        "token_type":"bearer"
    }


@router.get(
    "/user/list",
    summary="查询用户列表",
    description="管理员查询系统中的所有用户"
)
def user_list(
        db:Session = Depends(get_db),
        _admin=Depends(require_admin)
):

    users = get_user_list(db)

    data = [
        {
            "id": user.id,
            "username": user.username,
            "role": user.role
        }
        for user in users
    ]

    return success(
        data
    )


@router.get(
    "/user/me",
    summary="获取当前用户信息",
    description="通过JWT Token获取当前登录用户信息"
)
def get_me(
        current_user=Depends(get_current_user)
):

    data = {
        "id": current_user.id,
        "username": current_user.username,
        "role": current_user.role
    }

    return success(
        data
    )


@router.put(
    "/user/{user_id}/role",
    summary="修改用户角色",
    description="管理员修改用户权限角色，例如 user/admin"
)
def change_role(
        user_id:int,
        data:UserRoleUpdate,
        db:Session = Depends(get_db),
        _admin=Depends(require_admin)
):

    result = update_user_role(
        db,
        user_id,
        data.role
    )

    if not result:
        raise HTTPException(
            status_code=404,
            detail="用户不存在"
        )

    user_data = {
        "id": result.id,
        "username": result.username,
        "role": result.role
    }

    return success(
        user_data,
        "修改成功"
    )


@router.delete(
    "/user/{user_id}",
    summary="删除用户",
    description="管理员删除指定用户"
)
def remove_user(
        user_id:int,
        db:Session = Depends(get_db),
        _admin=Depends(require_admin),
        current_user=Depends(get_current_user)
):

    if current_user.id == user_id:
        raise HTTPException(
            status_code=400,
            detail="不能删除当前登录用户"
        )

    result = delete_user(
        db,
        user_id
    )

    if not result:
        raise HTTPException(
            status_code=404,
            detail="用户不存在"
        )

    return success(
        None,
        "删除成功"
    )