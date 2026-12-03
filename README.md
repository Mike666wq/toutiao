# Toutiao Backend

基于 FastAPI 框架开发的头条新闻后端 API，采用异步架构，支持高性能并发处理。

## 技术栈

- **Web 框架**: FastAPI
- **数据库**: MySQL 8.0
- **ORM**: SQLAlchemy 2.0（异步模式）
- **数据库驱动**: aiomysql
- **密码加密**: passlib + bcrypt
- **数据校验**: Pydantic v2

## 项目结构

```
toutiao_backend/
├── main.py                  # 应用入口
├── requirements.txt         # 依赖清单
├── scripts/
│   └── init_db.py           # 按 ORM 模型建表
├── config/
│   └── db_conf.py           # 数据库配置
├── models/
│   ├── news.py              # 新闻、分类 ORM 模型
│   └── users.py             # 用户、令牌 ORM 模型
├── schemas/
│   └── users.py             # 用户相关 Pydantic 模型
├── crud/
│   ├── news.py              # 新闻数据库操作
│   └── users.py             # 用户数据库操作
├── routers/
│   ├── news.py              # 新闻相关路由
│   └── users.py             # 用户相关路由
└── utils/
    ├── auth.py              # Token 认证依赖
    ├── security.py          # 密码加密工具
    ├── response.py          # 统一响应封装
    ├── exception.py         # 异常处理函数
    └── execption_handlers.py  # 异常处理器注册
```

## 数据表

| 表名 | 说明 |
|---|---|
| `news_category` | 新闻分类（`name`、`sort_order`） |
| `news` | 新闻（标题、简介、正文、封面、作者、分类、浏览量、发布时间） |
| `user` | 用户（用户名、密码哈希、昵称、头像、性别） |
| `user_token` | 登录令牌 |

建表由 `scripts/init_db.py` 按 ORM 模型生成，项目中没有 SQL 迁移文件。

## 功能模块

### 新闻模块

| 接口 | 方法 | 说明 |
|------|------|------|
| `/api/news/categories` | GET | 获取新闻分类列表 |
| `/api/news/list` | GET | 获取新闻列表（按分类筛选，支持分页） |
| `/api/news/detail` | GET | 获取新闻详情（含浏览量统计、相关新闻推荐） |

### 用户模块

| 接口 | 方法 | 说明 |
|------|------|------|
| `/api/user/register` | POST | 用户注册 |
| `/api/user/login` | POST | 用户登录，返回令牌 |
| `/api/user/info` | GET | 获取当前用户信息（需 `Authorization` 头） |
| `/api/user/update` | PUT | 修改用户信息 |
| `/api/user/password` | PUT | 修改密码 |

## 快速开始

### 环境要求

- Python 3.10+
- MySQL 8.0+

### 安装依赖

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 创建数据库

```sql
CREATE DATABASE news_app CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 配置数据库连接

`config/db_conf.py` 优先读取环境变量 `DATABASE_URL`，未设置时使用本地默认值：

```bash
export DATABASE_URL="mysql+aiomysql://root:<你的密码>@127.0.0.1:3306/news_app?charset=utf8mb4"
# Windows PowerShell:
# $env:DATABASE_URL = "mysql+aiomysql://root:<你的密码>@127.0.0.1:3306/news_app?charset=utf8mb4"
```

也可以直接修改 `config/db_conf.py` 中的默认值。连接串格式为
`mysql+aiomysql://<用户>:<密码>@<主机>:<端口>/<库名>?charset=utf8mb4`，
主机和端口两段都不能省略。

设置 `SQL_ECHO=1` 可打印执行的 SQL。

### 建表

```bash
python -m scripts.init_db
```

### 启动服务

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

启动后访问 <http://127.0.0.1:8000/docs> 查看 API 文档。

## 已知限制

- 没有自动化测试，也没有 CI。
- 建表脚本不会写入示例分类或新闻，首次运行后数据库为空。
- CORS 在 `main.py` 中配置为 `allow_origins=["*"]`，仅适合本地开发，部署前需改成具体来源。
