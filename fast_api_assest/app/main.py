from fastapi import FastAPI
from .router.routers import router as assets_router


app = FastAPI(title="Asset Management API")

app.include_router(assets_router)