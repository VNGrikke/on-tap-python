from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse
from database import engine, Base
from schemas import ResponseAPI
import router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Student Management API with MySQL")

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

app.include_router(router.router)