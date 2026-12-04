from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError

from app.database import Base, engine
from app.errors import validation_exception_handler
from app.routers.comments import router as comments_router
from app.routers.tickets import router as tickets_router
from app.routers.users import router as users_router


def create_app() -> FastAPI:
    application = FastAPI(
        title="Ticket Management API",
        description="API for managing users, support tickets and comments",
        version="1.0.0",
        servers=[{"url": "http://127.0.0.1:8000"}],
    )
    application.add_exception_handler(RequestValidationError, validation_exception_handler)
    application.include_router(users_router)
    application.include_router(tickets_router)
    application.include_router(comments_router)
    return application


app = create_app()
