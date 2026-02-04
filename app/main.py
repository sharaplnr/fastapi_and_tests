import json
import uvicorn

from fastapi import FastAPI, HTTPException
from http import HTTPStatus

from models.user import User

app = FastAPI()

users: list[User]

@app.get("/users/{user_id}", status_code=HTTPStatus.OK)
def get_user(user_id: int) -> User:
    if user_id > len(users):
        raise HTTPException(status_code=HTTPStatus.NOT_FOUND, detail="User not found")

    return users[user_id - 1]

@app.get("/users", status_code=HTTPStatus.OK)
def get_users() -> list[User]:
    return users


if __name__ == "__main__":
    with open("../users.json", "r") as file:
        users = json.load(file)

    for user in users:
        User.model_validate(user)

    uvicorn.run(app, port=8001)