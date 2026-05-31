# Toutiao Backend

基于 FastAPI 框架开发的头条新闻后端 API，采用异步架构，支持高性能并发处理。

## 技术栈

- **Web 框架**: FastAPI
- **数据库**: MySQL 8.0
- **ORM**: SQLAlchemy (异步模式)
- **数据库驱动**: aiomysql
- **密码加密**: passlib + bcrypt
- **数据校验**: Pydantic v2

## 项目结构

```
toutiao_backend/
├── main.py              # 应用入口
├── config/
│   └── db_conf.py       # 数据库配置
├── models/
│   ├── news.py          # 新闻、分类 ORM 模型
│   └── users.py         # 用户、令牌 ORM 模型
├── schemas/
│   └── users.py         # 用户相关 Pydantic 模型
├── crud/
│   ├── news.py          # 新闻数据库操作
│   └── users.py         # 用户数据库操作
├── routers/
│   ├── news.py          # 新闻相关路由
│   └── users.py         # 用户相关路由
└── utils/
    ├── auth.py          # Token 认证依赖
    ├── security.py      # 密码加密工具
    ├── response.py      # 统一响应封装
    ├── exception.py     # 异常处理函数
    └── execption_handlers.py  # 异常处理器注册
```

## 功能模块

### 新闻模块

| 接口 | 方法 | 说明 |
|------|------|------|
| `/api/news/categories` | GET | 获取新闻分类列表 |
| `/api/news/list` | GET | 获取新闻列表（支持分页） |
| `/api/news/detail` | GET | 获取新闻详情（含浏览量统计、相关新闻推荐） |

### 用户模块

| 接口 | 方法 | 说明 |
|------|------|------|
| `/api/user/register` | POST | 用户注册 |
| `/api/user/login` | POST | 用户登录 |
| `/api/user/info` | GET | 获取当前用户信息 |
| `/api/user/update` | PUT | 修改用户信息 |
| `/api/user/password` | PUT | 修改密码 |

## 快速开始

### 环境要求

- Python 3.10+
- MySQL 8.0+

### 安装依赖

```bash
pip install fastapi uvicorn sqlalchemy aiomysql passlib bcrypt pydantic
```

### 创建数据库

```sql
CREATE DATABASE news_app CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 修改数据库配置

编辑 `config/db_conf.py`，修改数据库连接信息：

```python
ASYNC_DATABASE_URL = "mysql+aiomysql://用户名:密码@localhost:3306/news_app?charset=utf8mb4"
```

### 启动服务

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

启动后访问 http://127.0.0.1:8000/docs 查看 API 文档。
