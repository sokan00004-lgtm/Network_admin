import os
from contextlib import asynccontextmanager
from urllib.parse import quote

import asyncpg


def _database_url() -> str:
    url = os.getenv("POSTGRESQL_URL")
    if url:
        return url

    user = quote(os.getenv("POSTGRES_USER", "admin"), safe="")
    password = quote(os.getenv("POSTGRES_PASSWORD", "adminadmin"), safe="")
    host = os.getenv("POSTGRES_HOST", "postgresql")
    port = os.getenv("POSTGRES_PORT", "5432")
    database = os.getenv("POSTGRES_DB", "database")
    return f"postgresql://{user}:{password}@{host}:{port}/{database}"


POSTGRESQL_URL = _database_url()


@asynccontextmanager
async def _connection():
    conn = await asyncpg.connect(POSTGRESQL_URL)
    try:
        yield conn
    finally:
        await conn.close()


async def create_table():
    sql = """
    CREATE TABLE IF NOT EXISTS users (
        id SERIAL PRIMARY KEY,
        username VARCHAR(50) NOT NULL,
        password VARCHAR(255) NOT NULL
    )
    """
    async with _connection() as conn:
        await conn.execute(sql)


async def create_user(username: str, password: str):
    sql = """
    INSERT INTO users (username, password)
    VALUES ($1, $2)
    """
    async with _connection() as conn:
        await conn.execute(sql, username, password)


async def read_user():
    sql = """
    SELECT id, username, password FROM users ORDER BY id
    """
    async with _connection() as conn:
        rows = await conn.fetch(sql)
    return [dict(row) for row in rows]


async def update_user(user_id: int, username: str, password: str):
    sql = """
    UPDATE users
    SET username = $1, password = $2
    WHERE id = $3
    """
    async with _connection() as conn:
        await conn.execute(sql, username, password, user_id)


async def delete_user(user_id: int):
    sql = """
    DELETE FROM users WHERE id = $1
    """
    async with _connection() as conn:
        await conn.execute(sql, user_id)


if __name__ == "__main__":
    import asyncio

    asyncio.run(create_table())
    print("success")
