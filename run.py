from fastapi import FastAPI
from app.routes import router

app = FastAPI(title="Wiremit Transfer Service")

app.include_router(router)