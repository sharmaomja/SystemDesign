from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database.init_db import init_db
from app.routes.posts import router as posts_router
from app.routes.users import router as users_router


@asynccontextmanager
async def lifespan(_: FastAPI):
    init_db()
    yield


app = FastAPI(title="Mini Twitter API", version="1.0.0", lifespan=lifespan)

app.include_router(users_router)
app.include_router(posts_router)


@app.get("/")
def health_check() -> dict[str, str]:
    return {"message": "Mini Twitter API is running"}
