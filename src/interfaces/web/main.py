"""FastAPI application."""
import structlog
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from ...infrastructure.config.settings import get_settings
from ...infrastructure.database.connection import mongodb_connection
from ..containers import Container
from .controllers import router as users_router

# Configure logging
structlog.configure(
    processors=[
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.dev.ConsoleRenderer(),
    ],
    wrapper_class=structlog.make_filtering_bound_logger(30),  # INFO level
    logger_factory=structlog.PrintLoggerFactory(),
    cache_logger_on_first_use=True,
)

logger = structlog.get_logger()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager."""
    # Startup
    settings = get_settings()
    logger.info("Starting application", app_name=settings.app_name)
    
    # Initialize container
    container = Container()
    
    # Initialize database connection manually
    mongodb_conn = container.mongodb_connection()
    await mongodb_conn.connect(settings.mongodb_url, settings.database_name)
    
    # Wire the container
    container.wire(modules=["src.interfaces.web.controllers"])
    app.container = container
    
    yield
    
    # Shutdown
    await mongodb_conn.disconnect()
    logger.info("Application shutdown complete")


def create_app() -> FastAPI:
    """Create FastAPI application."""
    settings = get_settings()
    
    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        description="Python microservice archetype with FastAPI, Hexagonal Architecture, DDD, CQRS",
        lifespan=lifespan,
    )
    
    # Add CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # Configure this properly for production
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # Include routers
    app.include_router(users_router)
    
    @app.get("/health")
    async def health_check():
        """Health check endpoint."""
        return {"status": "healthy", "service": settings.app_name}
    
    return app


# Create the application instance
app = create_app()
