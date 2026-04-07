from fastapi import FastAPI
from app.routes.alerts import router as alerts_router

app = FastAPI()

app.include_router(alerts_router)