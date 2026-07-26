from fastapi.responses import JSONResponse


def success(
        data=None,
        message="success",
        code=200
):

    return {
        "code": code,
        "message": message,
        "data": data
    }


def error(
        message="error",
        code=400
):

    return JSONResponse(
        status_code=code,
        content={
            "code": code,
            "message": message,
            "data": None
        }
    )