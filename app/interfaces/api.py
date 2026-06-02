import base64
import asyncio
from fastapi import APIRouter, UploadFile, File, HTTPException
from pathlib import Path
from app.application.comfy_service import ComfyService
from config import settings
import uuid
import httpx
from ..domain.entities import ImageURLRequest

router = APIRouter()

@router.post("/geturl")
async def generate_image(req: ImageURLRequest):
    """
    接收图片 URL，下载到本地临时目录，
    将图片传给 ComfyUI，返回 prompt_id
    """
    image_url = req.image_url

    # 1. 生成临时文件名
    suffix = Path(image_url).suffix or ".jpg"
    file_name = f"{uuid.uuid4().hex}{suffix}"
    file_path = settings.UPLOAD_FOLDER / file_name

    try:
        # 2. 下载图片
        async with httpx.AsyncClient(timeout=30) as client:
            resp = await client.get(image_url)
            resp.raise_for_status()

        with open(file_path, "wb") as f:
            f.write(resp.content)

        # 3. 调用 ComfyUI
        service = ComfyService()
        prompt_id = await service.create_task(file_path)

    except httpx.HTTPError as e:
        raise HTTPException(status_code=400, detail=f"图片下载失败: {e}")

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    # 打印请求的数据
    print(req)
    return {"prompt_id": prompt_id}

@router.post("/getbase64")
async def generate_image(file: UploadFile = File(...)):
    """
    接收文件，保存到本地临时目录，将图片传给comfyui，返回prompt_id给客户端
    """
    # 1. 将上传的图片临时保存
    file_path = settings.UPLOAD_FOLDER / file.filename
    with open(file_path, "wb") as f:
        f.write(await file.read())

    try:
        service = ComfyService()
        prompt_id = await service.create_task(file_path)

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    # # 将 prompt_id 原封不动返回给前端，前端用它去 /result/ 查询状态
    return {"prompt_id": prompt_id}

@router.get("/result/{prompt_id}")
async def result(prompt_id: str):
    """
    客户端轮询此接口，FastAPI 每次收到请求都会去 ComfyUI 查询图片生成的url
    """
    service = ComfyService()
    resp = await service.get_image_url(prompt_id)
    return resp