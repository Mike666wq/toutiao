"""按 ORM 模型创建数据表（一次性初始化脚本）。

用法：
    python -m scripts.init_db

会读取 config/db_conf.py 的 DATABASE_URL，创建 news_category、news、
user、user_token 四张表。重复执行是安全的（CREATE TABLE IF NOT EXISTS）。
"""

import asyncio

from models.news import Base as NewsBase
from models.users import Base as UserBase
from config.db_conf import async_engine


async def main() -> None:
    async with async_engine.begin() as conn:
        await conn.run_sync(NewsBase.metadata.create_all)
        await conn.run_sync(UserBase.metadata.create_all)
    await async_engine.dispose()
    print("数据表创建完成。")


if __name__ == "__main__":
    asyncio.run(main())
