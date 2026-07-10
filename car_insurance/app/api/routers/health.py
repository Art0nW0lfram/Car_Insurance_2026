from fastapi import APIRouter

health_router = APIRouter(tags=["System"])

@health_router.get(
    "/health",
    summary="Health Check",
    description="Check if the API is running.",
)
def health_check() -> dict[str, str]:
    return {"status": "ok"}