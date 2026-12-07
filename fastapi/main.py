from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def reaf_root():
    return {"message": "SEAN Sok An"}


@app.post("/")
def reaf_root(name: str, age: int):
    return {"name":name, "age": age}