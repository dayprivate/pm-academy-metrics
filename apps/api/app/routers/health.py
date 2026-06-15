from fastapi import APIRouter

from apps.api.app.schemas.common import HealthResponse
from apps.api.app.settings import get_settings

router = APIRouter(tags=["health"])


@router.get("/health", response_model=HealthResponse)
def health_check() -> HealthResponse:
    settings = get_settings()
    return HealthResponse(status="ok", environment=settings.environment)

