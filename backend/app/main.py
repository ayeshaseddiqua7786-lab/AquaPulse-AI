"""FastAPI application factory with CORS and structured error handlers."""

from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.api.routes import router
from app.core.config import get_settings
from app.database import initialize_database


def create_app() -> FastAPI:
    settings = get_settings()
    initialize_database()

    app = FastAPI(
        title=settings.app_name,
        version="1.0.0",
        description=(
            "AquaPulse AI — predictive water resilience and neighborhood intelligence API."
        ),
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.exception_handler(HTTPException)
    async def http_exception_handler(
        _request: Request, exc: HTTPException
    ) -> JSONResponse:
        if isinstance(exc.detail, dict):
            payload = exc.detail
        else:
            payload = {
                "error": "Request error",
                "detail": str(exc.detail),
                "code": f"HTTP_{exc.status_code}",
            }
        return JSONResponse(status_code=exc.status_code, content=payload)

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(
        _request: Request, exc: RequestValidationError
    ) -> JSONResponse:
        return JSONResponse(
            status_code=422,
            content={
                "error": "Validation error",
                "detail": str(exc.errors()),
                "code": "VALIDATION_ERROR",
            },
        )

    app.include_router(router)
    return app


app = create_app()
