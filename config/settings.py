from pathlib import Path

# ----------------------------
# ComfyUI 配置
# ----------------------------
COMFYUI_HOST = "http://127.0.0.1:8188"  # ComfyUI URL
WORKFLOW_PATH = Path(__file__).parent.parent / "workflow" / "Draft2Realistic.json"

# ----------------------------
# ComfyUI 节点序号
# ----------------------------
INPUT_IMAGE_NODE_ID = "24"  # 输入图片节点ID
SEED_NODE_ID = "20"         # 随机种子节点ID
IMAGE_OSS_URL_NODE_ID = "31"  # 图片URL节点ID


OUT_PUT_IMAGE_NODE_ID = "198"  # 输出图片节点ID 基本废弃

# ----------------------------
# 上传配置
# ----------------------------
UPLOAD_FOLDER = Path(__file__).parent.parent / "uploads"  # FastAPI 临时保存上传图片
UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)

# ----------------------------
# 其他全局配置
# ----------------------------
REQUEST_TIMEOUT = 180  # 请求 ComfyUI 超时时间（秒）
