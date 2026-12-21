from contextlib import asynccontextmanager

from fastapi import FastAPI

from db import create_table, create_user, delete_user, read_user, update_user


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_table()
    yield


app = FastAPI(lifespan=lifespan)


@app.post("/create_user")
async def create_user_endpoint(username: str, password: str):
    await create_user(username, password)
    return {"status": "created"}


@app.get("/read_user")
async def read_user_endpoint():
    return await read_user()


@app.put("/update_user")
async def update_user_endpoint(id: int, username: str, password: str):
    await update_user(id, username, password)
    return {"status": "updated"}


@app.delete("/delete_user")
async def delete_user_endpoint(id: int):
    await delete_user(id)
    return {"status": "deleted"}
