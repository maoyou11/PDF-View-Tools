

from fastapi import APIRouter


# 注册根路由
pdf_router = APIRouter(prefix="/api/pdf", tags=["pdf"])
history_pdf_router = APIRouter(prefix="/api/history/pdf", tags=["history"])


@pdf_router.get("/get/data/{id}")
async def pdf_get_data(id):
    print(id)
    pass


@pdf_router.get("/get/{id}")
async def id_get_pdf(id):
    print(id)
    pass


@history_pdf_router.get("get")
async def get_history(page: int, size: int):
    offset_num = (page - 1) * size

    print("offset", offset_num, "size", size)

    pass







