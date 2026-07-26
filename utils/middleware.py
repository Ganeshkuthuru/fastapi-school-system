import time

from fastapi import Request

from utils.logger import logger


async def log_requests(
        request: Request,
        call_next
):

    start_time = time.time()

    logger.info(
        f"请求开始: {request.method} {request.url.path}"
    )

    response = await call_next(request)

    end_time = time.time()

    cost_time = round(
        (end_time - start_time) * 1000,
        2
    )

    logger.info(
        f"请求结束: "
        f"{request.method} {request.url.path} "
        f"状态码:{response.status_code} "
        f"耗时:{cost_time}ms"
    )

    return response