from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from src.presentation.fastapi.routes.incident.api import ROUTER

app = FastAPI(
    title="Incident API",
    description="Incident API",
    version="1.0",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(ROUTER)

#docker
#alembic
#дописать main
#.env
