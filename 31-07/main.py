from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from database import engine, Base
from schemas import ResponseAPI
import router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Student Validation API")

@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content=ResponseAPI(
            status_code=exc.status_code,
            message="Thất bại",
            error=exc.detail,
            path=request.url.path
        ).model_dump(mode="json")
    )

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content=ResponseAPI(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            message="Dữ liệu đầu vào không hợp lệ",
            error=str(exc.errors()), # Liệt kê chi tiết trường nào bị sai
            path=request.url.path
        ).model_dump(mode="json")
    )

app.include_router(router.router)