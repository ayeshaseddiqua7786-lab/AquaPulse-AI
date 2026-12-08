"""Uvicorn entrypoint for Future Risk Radar 2031 backend."""

import uvicorn
from app.core.config import get_settings
from app.main import app

if __name__ == "__main__":
    settings = get_settings()
    uvicorn.run("app.main:app", host=settings.host, port=settings.port, reload=True)
