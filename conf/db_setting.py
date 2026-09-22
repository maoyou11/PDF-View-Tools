
# pip install sqlalchemy[asyncio] aiomysql


from __future__ import annotations
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from db.model import Base

# 1. 创建异步引擎
DATABASE_USERNAME = "root"
DATABASE_PASSWORD = "123"
DATABASE_HOST = "localhost"
DATABASE_PORT = 3306
DATABASE_NAME = "pdf_view_tools"
DB_CHARSET = "utf8mb4"

ASYNC_DATABASE_URL = (
    f"mysql+aiomysql://{DATABASE_USERNAME}:{DATABASE_PASSWORD}"
    f"@{DATABASE_HOST}:{DATABASE_PORT}/{DATABASE_NAME}"
    f"?charset={DB_CHARSET}"
)

async_engine = create_async_engine(
    ASYNC_DATABASE_URL,
    echo=True,  # 可选，输出SQL日志
    pool_size=10,  # 设置连接池活跃的连接数
    max_overflow=20,  # 允许额外的连接数
    pool_recycle=300,  # 5分钟回收连接，防止断连
)

# SQLAlchemy 异步会话工厂
async_session_local = async_sessionmaker(
    bind=async_engine,  # 数据库连接引擎
    class_=AsyncSession,  # 指定工厂生成的会话类型为异步会话(默认)
    expire_on_commit=False
)

# 获取 AsyncSession 数据库会话对象
async def get_database():
    async with async_session_local() as session:
        yield session


async def create_tables():
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)



