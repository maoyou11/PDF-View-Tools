
# pip install sqlalchemy[asyncio] aiomysql


from __future__ import annotations
import uuid
from datetime import datetime
from typing import Optional
from sqlalchemy import String, DateTime, Index, func
from sqlalchemy.dialects.mysql import BINARY, INTEGER, CHAR
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import declarative_base, sessionmaker, Mapped, mapped_column
from sqlalchemy import text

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


Base = declarative_base()

# 公共时间Mixin（数据库自动时间戳）
class TimeColumnMixin:
    create_time: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=func.now(),
        name="gmt_create",
        comment="创建时间",
    )
    update_time: Mapped[datetime] = mapped_column(
        DateTime,
        # 问题解决: gmt_modified 依旧缺少 `ON UPDATE CURRENT_TIMESTAMP`
        server_default=text("CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP"),
        name="gmt_modified",
        comment="更新时间",
    )


# ORM模型（继承Mixin，去除重复时间字段）
class UserSelect(Base, TimeColumnMixin):
    """用户表"""
    __tablename__ = "user_select"
    __table_args__ = (
        Index("idx_user_select_name", "name"),
        {"comment": "用户表"}
    )
    pk_id: Mapped[uuid.UUID] = mapped_column(BINARY(16), primary_key=True, nullable=False)
    name: Mapped[str] = mapped_column(String(20), nullable=False)
    # 问题: uk_user_id丢失COLLATE utf8mb4_bin
    uk_user_id: Mapped[str] = mapped_column(CHAR(18, collation="utf8mb4_bin"), nullable=False, unique=True, comment="身份证")
    uk_mobile_phone_number: Mapped[str] = mapped_column(String(11), nullable=False, unique=True, comment="手机号")
    salary_id: Mapped[int] = mapped_column(INTEGER(unsigned=True), nullable=False, comment="薪资id")
    address_id: Mapped[int] = mapped_column(INTEGER(unsigned=True), nullable=False, comment="地址id")
    position_id: Mapped[int] = mapped_column(INTEGER(unsigned=True), nullable=False, comment="职位id")


class UserSalarySelect(Base, TimeColumnMixin):
    """薪资表"""
    __tablename__ = "user_salary_select"
    __table_args__ = {"comment": "薪资表"}
    pk_salary_id: Mapped[int] = mapped_column(INTEGER(unsigned=True), primary_key=True, autoincrement=True)
    salary: Mapped[int] = mapped_column(INTEGER(unsigned=True), nullable=False, comment="薪资(月)")


class UserAddressSelect(Base, TimeColumnMixin):
    """地址表"""
    __tablename__ = "user_address_select"
    __table_args__ = {"comment": "地址表"}
    pk_address_id: Mapped[int] = mapped_column(INTEGER(unsigned=True), primary_key=True, autoincrement=True)
    address: Mapped[Optional[str]] = mapped_column(String(25), nullable=True, comment="地址")


class UserPositionSelect(Base, TimeColumnMixin):
    """职位表"""
    __tablename__ = "user_position_select"
    __table_args__ = {"comment": "职位表"}
    pk_position_id: Mapped[int] = mapped_column(INTEGER(unsigned=True), primary_key=True, autoincrement=True)
    uk_position: Mapped[str] = mapped_column(String(8), nullable=False, unique=True, comment="职位")


class HistoryPdfShow(Base):
    """查看历史文件表（原SQL只有gmt_create，没有更新时间，**不继承Mixin**）"""
    __tablename__ = "history_pdf_show"
    __table_args__ = {"comment": "查看历史文件表"}
    pk_history_id: Mapped[int] = mapped_column(INTEGER(unsigned=True), primary_key=True, autoincrement=True)
    user_id: Mapped[uuid.UUID] = mapped_column(BINARY(16), nullable=False)
    gmt_create: Mapped[datetime] = mapped_column(
        DateTime, insert_default=func.now(), comment="查看时间"
    )


class UserFileSelect(Base):
    """文件表（原SQL只有gmt_create，没有更新时间，**不继承Mixin**）"""
    __tablename__ = "user_file_select"
    __table_args__ = (
        Index("idx_user_file_select_name_path", "show_file_name", "show_file_path"),
        {"comment": "文件表"}
    )
    pk_user_id: Mapped[uuid.UUID] = mapped_column(BINARY(16), primary_key=True, nullable=False)
    show_file_path: Mapped[str] = mapped_column(String(125), nullable=False, comment="文件地址")
    show_file_name: Mapped[str] = mapped_column(String(50), nullable=False, comment="文件名称")
    gmt_create: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now(), comment="创建时间"
    )


async def create_tables():
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

