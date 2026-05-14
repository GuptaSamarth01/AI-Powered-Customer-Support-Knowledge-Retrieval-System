from fastapi import FastAPI

from app.api.routes.health import router as health_router
from app.api.routes.upload import router as upload_router

from app.core.config import settings
from app.core.logging_config import logger

app = FastAPI(title=settings.APP_NAME)

app.include_router(health_router)
app.include_router(upload_router)

@app.on_event("startup")
async def startup_event():
    logger.info("Application started successfully")

@app.get("/")
async def root():
    return {
        "message": "AI Support System Backend Running"
    }