import base64
import json
from pathlib import Path
from app.infrastructure.comfy_http import ComfyUIClient
from config import settings
from fastapi import HTTPException
import random

class ComfyService:
    def __init__(self):
        self.client = ComfyUIClient()
        # 任务缓存（简单内存字典）
        # self.tasks = {}

    def load_workflow(self) -> dict:
        """
        读取本地workflow模板
        """
        with open(settings.WORKFLOW_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
        
    def replace_image_in_workflow(self, workflow: dict, image_name: str, node_id: str = "24") -> dict:
        """
        替换workflow里输入节点的图片
        """
        workflow[node_id]["inputs"]["image"] = image_name
        return workflow
    
    def replace_seed_in_workflow(self, workflow: dict, seed: int, node_id: str = "20") -> dict:
        """
        替换workflow里随机种子
        """
        workflow[node_id]["inputs"]["seed"] = seed
        return workflow

    async def create_task(self, image_path: Path):
        """
        创建推理任务，返回prompt_id
        """

        # 1. 上传图片
        upload_result = self.client.upload_image(image_path)
        uploaded_name = upload_result["name"]

        # 2. 读取 workflow
        workflow = self.load_workflow()

        # 3. 替换 workflow 输入图片
        workflow = self.replace_image_in_workflow(workflow, uploaded_name)

        # 4.随机种子
        seed = random.randint(1, 1000000)
        workflow = self.replace_seed_in_workflow(workflow, seed)

        # 5. 发送推理请求
        try:
            prompt_result = self.client.send_prompt(workflow)
            prompt_id = prompt_result["prompt_id"]
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"{workflow}")

        return prompt_id
    
    async def get_result(self, prompt_id: str):
        """
        查询图片file
        """
        
        # 去 /history/{prompt_id}查询
        try:
            history = self.client.view_history(prompt_id)[f"{prompt_id}"]["outputs"]["198"]["images"][0]
        except Exception as e:
            return {"status": "404", "message": "任务还在生成中，请继续轮询"}
        
        # 获取文件
        filename = history["filename"]
        raw = self.client.view_image(filename)

        # 转base64
        b64 = base64.b64encode(raw).decode("utf-8")

        # 标记完成

        # return {"status": "200", "image": b64}
        
        # return {"status": "200", "image": f"data:image/png;base64,{b64}"}
        return {"status": "200", "image": f"{b64}"}
    
    async def get_image_url(self, prompt_id: str):
        """
        查询图片的OSS的URL地址
        """

        try:
            history = self.client.view_history(prompt_id)[f"{prompt_id}"]["outputs"]["31"]["text"][0]
        except Exception as e:
            return {"status": "404", "message": "任务还在生成中，请继续轮询"}
        
        url = self.client.view_image_url(prompt_id)[f"{prompt_id}"]["outputs"]["31"]["text"][0]
        
        return {"status": "200", "url": url}