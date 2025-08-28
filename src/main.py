from fastapi import FastAPI
from src.auth.router import auth_router
from src.users.router import user_router

app = FastAPI(root_path="/api/v1")
app.include_router(auth_router)
app.include_router(user_router)
