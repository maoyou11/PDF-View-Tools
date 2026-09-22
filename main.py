

from fastapi import FastAPI
from contextlib import asynccontextmanager
from fastapi.middleware.cors import CORSMiddleware

from core.urls import pdf_router, history_pdf_router
from conf.db_setting import create_tables, async_engine
from conf.common_settings import CORS_ORIGINS, CORS_CREDENTIALS, CORS_METHODS, CORS_HEADERS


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


# 添加CORS跨域中间件
app.add_middleware(
    CORSMiddleware,
    # 允许所有来源，生产环境不要用*，改成前端域名
    allow_origins=CORS_ORIGINS,
    # 允许携带 Cookie、Token 凭证
    allow_credentials=CORS_CREDENTIALS,
    # 允许所有请求方法 GET/POST/PUT/DELETE等
    allow_methods=CORS_METHODS,
    # 允许所有请求头
    allow_headers=CORS_HEADERS,
)
