from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from app.routes import tasks, sessions

# Resolved from this file so the app works from any folder.
STATIC_DIR = Path(__file__).resolve().parent.parent / "static"

app = FastAPI(title="FlowState Assist API")

app.include_router(tasks.router, prefix="/api/v1")
app.include_router(sessions.router, prefix="/api/v1")

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/")
async def root():
    return FileResponse(STATIC_DIR / "index.html")
