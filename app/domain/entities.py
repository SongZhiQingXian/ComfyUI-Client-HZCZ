from pydantic import BaseModel, Field
from typing import Optional, Any

# ----------------------------
# 上传图片请求
# ----------------------------
class UploadImageRequest(BaseModel):
    filename: str
    filedata: bytes

# New
class ImageURLRequest(BaseModel):
    image_url: str


# ----------------------------
# 推理请求（封装 workflow）
# ----------------------------
class InferenceRequest(BaseModel):
    prompt: Optional[Any] = Field(
        None, description="完整 workflow JSON 或者 None 使用默认 workflow"
    )
    # 如果以后扩展其他参数可以加在这里

# ----------------------------
# 推理返回结果
# ----------------------------
class InferenceResponse(BaseModel):
    success: bool
    prompt_id: Optional[int] = Field(
        None, description="如果推理成功，返回 ComfyUI 生成的 prompt ID"
    )
    message: Optional[str] = None
