from fastapi import FastAPI
from app.api.routes.items import router
from app.db.base import Base
from app.db.session import engine

app = FastAPI(title="Items API")

Base.metadata.create_all(bind=engine)

app.include_router(router)
