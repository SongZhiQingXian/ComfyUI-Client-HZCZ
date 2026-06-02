import requests
from pathlib import Path
from config import settings
from typing import Any
import json

class ComfyUIClient:
    def __init__(self, base_url: str = settings.COMFYUI_HOST, timeout: int = settings.REQUEST_TIMEOUT):
        self.base_url = base_url
        self.timeout = timeout

    def upload_image(self, file_path: Path, overwrite: str = "0", input_type: str = "input") -> dict:
        """
        上传图片到 ComfyUI
        """
        with open(file_path, "rb") as f:
            files = {"image": f}
            data = {
                "overwrite": overwrite,
                "type": input_type
            }
            response = requests.post(f"{self.base_url}/upload/image", files=files, data=data)
            response.raise_for_status()
            return response.json()

    def send_prompt(self, workflow: dict) -> dict:
        """
        发送workflow到ComfyUI执行
        """
        payload = {"prompt": workflow}
        response = requests.post(f"{self.base_url}/prompt", json=payload)
        response.raise_for_status()
        return response.json()
    
    def view_history(self, prompt_id: int) -> dict:
        """
        获取ComfyUI上的推理历史记录
        """
        response = requests.get(f"{self.base_url}/history/{prompt_id}")
        response.raise_for_status()
        return response.json() # 返回示例{'filename': 'ComfyUI_00009_.png', 'subfolder': '', 'type': 'output'}
    
    # 丢弃
    def view_image(self, filename: str) -> bytes:
        """
        获取ComfyUI上的图片数据
        """
        response = requests.get(f"{self.base_url}/view", params={"filename": filename})
        response.raise_for_status()
        return response.content
    
    # 未使用
    def view_image_url(self, prompt_id: str) -> str:
        """
        获取ComfyUI上图片的URL
        """
        response = requests.get(f"{self.base_url}/history/{prompt_id}")
        result = json.loads(response.content)
        # url = result[f"{prompt_id}"]["outputs"]["216"]["text"][0]
        return result