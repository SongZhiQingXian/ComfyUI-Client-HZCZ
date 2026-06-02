from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.interfaces import api

app = FastAPI(title="ComfyUI Proxy API")

# 注册路由
app.include_router(api.router, prefix="/api")

# 允许所有域名跨域访问
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],       # 允许所有来源
    allow_credentials=True,    # 允许携带cookie、授权头等信息
    allow_methods=["*"],       # 允许所有HTTP方法
    allow_headers=["*"],       # 允许所有请求头
)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)