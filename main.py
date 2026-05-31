from fastapi import FastAPI
from routers import news, users
from fastapi.middleware.cors import CORSMiddleware

from utils.execption_handlers import register_exception_handlers

app = FastAPI()

# 注册异常处理器
register_exception_handlers(app)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # 允许的源，开发环境下使用*，生产环境请指定具体源
    allow_credentials=True, # 允许携带 Cookie
    allow_methods=["*"],    # 允许的请求方法
    allow_headers=["*"],    # 允许的请求头
)

# 挂载路由/注册路由
app.include_router(news.router)
app.include_router(users.router)

@app.get("/")
async def root():
    return {"message": "Hello World"}
