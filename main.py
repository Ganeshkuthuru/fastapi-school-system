from fastapi import FastAPI, HTTPException
from fastapi.exceptions import RequestValidationError
from routers import school,user
from database import Base,engine
from utils.exception import (
    validation_exception_handler,
    http_exception_handler
)
from utils.middleware import log_requests
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(_app: FastAPI):

    Base.metadata.create_all(
        bind=engine
    )

    yield


app = FastAPI(

    title="学校管理系统",

    description="""
    FastAPI后台管理系统

    功能:
    - 用户管理
    - JWT认证
    - 学校信息管理
    - 管理员权限控制
    """,

    version="1.0.0",

    lifespan=lifespan
)


app.middleware(
    "http"
)(log_requests)


app.add_exception_handler(
    RequestValidationError,
    validation_exception_handler
)


app.add_exception_handler(
    HTTPException,
    http_exception_handler
)


# 注册路由
app.include_router(
    school.router
)


app.include_router(
    user.router
)


@app.get(
    "/",
    include_in_schema=False
)
def home():

    return {
        "message":"Hello FastAPI"
    }