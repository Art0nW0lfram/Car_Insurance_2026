from uuid import UUID
from fastapi import APIRouter, Depends, Query

from app.api.deps import get_history_service
from app.services.history_service import HistoryService

history_router = APIRouter(prefix="/api/cars", tags=["History"])

@history_router.get("/{car_id}/history")
def get_car_history(
    car_id: UUID,
    type: str | None = Query(None, description="Filter on: type (POLICY or CLAIM)"),
    history_service: HistoryService = Depends(get_history_service)
):
    """Get car policy and claim history."""
    return history_service.get_history(car_id=car_id, filter_type=type)