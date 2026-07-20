from fastapi import FastAPI

from app.api.routers.cars import cars_router
from app.api.routers.licenses import licenses_router
from app.api.routers.claims import claims_router
from app.api.routers.history import history_router
from app.api.routers.owner import owners_router
from app.exceptions.register_handlers import register_custom_exception_handlers
from app.middleware.pagination import PaginationMiddleware
from app.utils.logging import configure_logging
from app.api.routers.health import health_router
from app.api.routers.policies import policies_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Insurance API",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"], 
    allow_headers=["*"],
)

configure_logging()
app.add_middleware(PaginationMiddleware)

app.include_router(licenses_router)
app.include_router(owners_router)
app.include_router(cars_router)
register_custom_exception_handlers(app)
app.include_router(health_router)
app.include_router(policies_router)
app.include_router(claims_router)
app.include_router(history_router)