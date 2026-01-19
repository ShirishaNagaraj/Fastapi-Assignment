from fastapi import FastAPI
from utils.lifespan import lifespan
from routers.user_router import router

app = FastAPI(lifespan=lifespan)
app.include_router(router)
