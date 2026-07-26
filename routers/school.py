from utils.auth import get_current_user
from fastapi import HTTPException
from utils.response import success
from utils.auth import require_admin
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from schemas.school import (
    SchoolCreate,
    SchoolUpdate,
    SchoolResponse
)

from services.school_service import (
    get_school_list,
    get_school_by_id,
    create_school,
    update_school,
    delete_school
)


router = APIRouter(

    prefix="",

    tags=[
        "学校管理"
    ]

)


@router.get(
    "/school/list",
    summary="查询学校列表",
    description="分页查询所有学校"
)
def get_school_list_api(
        page:int = 1,
        size:int = 10,
        db:Session = Depends(get_db)
):

    data = get_school_list(
        db,
        page,
        size
    )

    result = [
        SchoolResponse.model_validate(item).model_dump()
        for item in data
    ]

    return success(result)


@router.get(
    "/school/{school_id}",
    summary="查询学校详情"
)
def get_school(
        school_id:int,
        db:Session = Depends(get_db)
):

    data = get_school_by_id(
        db,
        school_id
    )

    if not data:
        raise HTTPException(
            status_code=404,
            detail="学校不存在"
        )

    result = SchoolResponse.model_validate(
        data
    ).model_dump()

    return success(
        result
    )


@router.post(
    "/school",
    summary="新增学校",
    description="管理员新增学校信息"
)
def add_school(
        school: SchoolCreate,
        db: Session = Depends(get_db),
        _admin=Depends(require_admin)
):
    result = create_school(
        db,
        school
    )

    data = SchoolResponse.model_validate(
        result
    )

    return success(
        data.model_dump(),
        "新增成功"
    )


@router.put(
    "/school/{school_id}",
    summary="修改学校信息"
)
def edit_school(
        school_id:int,
        school:SchoolUpdate,
        db:Session = Depends(get_db),
        _admin=Depends(require_admin)

):

    result = update_school(
        db,
        school_id,
        school
    )

    if not result:
        raise HTTPException(
            status_code=404,
            detail="学校不存在"
        )

    data = SchoolResponse.model_validate(
        result
    ).model_dump()

    return success(
        data,
        "修改成功"
    )


@router.delete(
    "/school/{school_id}",
    summary="删除学校"
)
def remove_school(
        school_id:int,
        db:Session = Depends(get_db),
        _admin=Depends(require_admin)
):

    result = delete_school(
        db,
        school_id
    )

    if result:
        return success(
            message="删除成功"
        )

    return {
        "code":404,
        "message":"学校不存在"
    }