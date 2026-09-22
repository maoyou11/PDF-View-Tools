import uuid

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, text

from conf.db_setting import get_database
from db.model import UserFileSelect, UserSelect
from conf.common_settings import *
from lib.common import *




# 注册根路由
pdf_router = APIRouter(prefix="/api/pdf", tags=["pdf"])
history_pdf_router = APIRouter(prefix="/api/history/pdf", tags=["history"])


@pdf_router.get("/get/data/{id}")
async def pdf_get_data(id: str, db: AsyncSession = Depends(get_database)):
    """通过uuid查询出对应的文件"""
    print("JWT 验证")

    try:
        uid = uuid.UUID(id)
    except ValueError:
        raise HTTPException(status_code=400, detail="无效的id格式")

    data = await db.get(UserFileSelect, uid.bytes)

    path = await join_file_path(data)

    print(path)

    print("调用文件发送")


@pdf_router.get("/get/where")
async def key_get_id(key: str, value: str, db: AsyncSession = Depends(get_database)):
    """通过字段查询id"""
    print("JWT 验证")

    if key not in SELECT_KEY:
        raise HTTPException(status_code=403, detail="无权限访问")

    res = await db.execute(
        select(UserSelect).where(
            getattr(UserSelect, key) == value
        )
    )

    row = res.scalar_one_or_none()

    if not row:
        raise HTTPException(status_code=404, detail="数据不存在")

    # 转化字节串 uuid
    uid = uuid.UUID(bytes=row.pk_id)

    return {
        "code": 200,
        "message": "数据查询成功",
        "data": uid
    }


@history_pdf_router.get("get")
async def get_history(page: int, size: int, db: AsyncSession = Depends(get_database)):
    offset_num = (page - 1) * size

    print("offset", offset_num, "size", size)

    if page < 1 or size < 1:
        raise HTTPException(status_code=400, detail="页码和分页大小必须大于0")

    stmt = text("SELECT * FROM pdf_file_history_show LIMIT :offset_num,:size").bindparams(
        offset_num=offset_num,
        size=size
    )
    result = await db.execute(stmt)
    datas = result.mappings().all()

    """
    [name, gmt_create]
    """

    select_datas = []
    for data in datas:
        name = getattr(data, "name")
        gmt_create = getattr(data, "gmt_create")

        select_datas.append((name, gmt_create))

    return {
        "code": 200,
        "message": "获取历史成功",
        "data": select_datas
    }







