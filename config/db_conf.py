from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

# 数据库URL
ASYNC_DATABASE_URL = "mysql+aiomysql://root:1@localhost:3306/news_app?charset=utf8mb4"

# 创建异步引擎
async_engine = create_async_engine(
    ASYNC_DATABASE_URL,
    echo=True, # 可选，是否打印 SQL日志
    pool_size=10, # 设置连接池中保持的持久的连接数
    max_overflow=20, # 允许连接池中连接数溢出的最大值
)

# 创建异步会话工厂
AsyncSessionLocal = async_sessionmaker(
    bind=async_engine, # 指定引擎
    class_=AsyncSession, # 指定会话类
    expire_on_commit=False # 设置为 False，表示会话对象在提交时将不关闭连接
)

# 依赖项，用于获取数据库会话
async def get_db():
    async with AsyncSessionLocal() as session:
        try:
            yield session               # 返回数据库会话给路由处理函数
            await session.commit()      # 提交事务
        except Exception:
            await session.rollback()    # 有异常，回滚
            raise
        finally:
            await session.close()       # 关闭会话