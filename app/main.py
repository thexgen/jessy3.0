from fastapi import FastAPI

from app.api.v1.endpoints import routers

app = FastAPI(title="AI Knowledge Platform")

app.include_router(routers.api_router)
