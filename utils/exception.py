from fastapi import Request, HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse


async def validation_exception_handler(
        _request: Request,
        exc: RequestValidationError
):

    return JSONResponse(

        status_code=422,

        content={
            "code":422,
            "message":"参数错误",
            "data":exc.errors()
        }

    )


async def http_exception_handler(
        _request: Request,
        exc: HTTPException
):

    return JSONResponse(

        status_code=exc.status_code,

        content={
            "code":exc.status_code,
            "message":exc.detail,
            "data":None
        }

    )