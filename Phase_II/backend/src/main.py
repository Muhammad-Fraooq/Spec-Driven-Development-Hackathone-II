import logging
import time
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from src.config.setting import get_settings
from src.database.session import init_db
from src.routers import auth, tasks

settings = get_settings()

# =========================
# Logging Configuration
# =========================
logging.basicConfig(
    level=logging.INFO if settings.ENVIRONMENT != "production" else logging.WARNING,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger("app")


# =========================
# Lifespan
# =========================
@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Application startup initiated")

    if settings.ENVIRONMENT == "development":
        logger.info("Running in development mode")
        init_db()
    else:
        logger.info("Production mode detected — skipping DB auto-creation")

    yield

    logger.info("Application shutdown completed")


# =========================
# App Instance
# =========================
app = FastAPI(
    title="Todo Full-Stack API",
    version="1.0.0",
    description="Production-ready backend for Todo application using FastAPI, Neon, and JWT authentication.",
    lifespan=lifespan,
    docs_url="/docs" if settings.ENVIRONMENT != "production" else None,
    redoc_url="/redoc" if settings.ENVIRONMENT != "production" else None,
)


# =========================
# Middleware
# =========================

# ---- CORS ----
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---- Request Timing ----
@app.middleware("http")
async def request_timing_middleware(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    duration = round(time.time() - start_time, 4)
    response.headers["X-Process-Time"] = str(duration)
    logger.info(f"{request.method} {request.url.path} - {duration}s")
    return response


# =========================
# Global Exception Handler
# =========================
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.exception(f"Unhandled error: {exc}")
    return JSONResponse(
        status_code=500,
        content={"detail": f"Internal server error: {str(exc)}"},
    )


# =========================
# Routers
# =========================
app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(tasks.router, tags=["Tasks"])  # tasks router already has /api prefix


# =========================
# Health and Root
# =========================
@app.get("/health", tags=["Health"])
def health_check():
    return {
        "status": "healthy",
        "environment": settings.ENVIRONMENT,
        "message": "Server is running smoothly"
    }


@app.get("/", tags=["Root"])
def read_root():
    return {
        "environment": settings.ENVIRONMENT,
        "status": "running",
    }
