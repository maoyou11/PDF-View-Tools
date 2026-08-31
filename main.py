

from fastapi import FastAPI
from contextlib import asynccontextmanager

from core.urls import pdf_router, history_pdf_router
from conf.db_setting import create_tables, async_engine


# 注册异步上下文管理器
@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_tables()
    yield
    # 关闭时执行
    await async_engine.dispose()

app = FastAPI(lifespan=lifespan)


@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}


# 注册路由
app.include_router(pdf_router)
app.include_router(history_pdf_router)


