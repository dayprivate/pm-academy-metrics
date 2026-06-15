from datetime import datetime, timedelta, timezone

from fastapi import APIRouter

from apps.api.app.schemas.common import SyncRunResponse, SyncStatusResponse
from apps.api.app.services.metrics_service import get_dataset
from apps.api.app.settings import get_settings

router = APIRouter(prefix="/sync", tags=["sync"])


@router.get("/status", response_model=SyncStatusResponse)
def sync_status() -> SyncStatusResponse:
    settings = get_settings()
    last_run = datetime.now(timezone.utc) - timedelta(minutes=42)
    return SyncStatusResponse(
        status="idle",
        last_run_at=last_run.isoformat(),
        mode=settings.sync_mode,
    )


@router.post("/run", response_model=SyncRunResponse)
def run_sync() -> SyncRunResponse:
    started_at = datetime.now(timezone.utc)
    records_processed = (
        len(get_dataset()["students"])
        + len(get_dataset()["contents"])
        + len(get_dataset()["responses"])
    )
    finished_at = started_at + timedelta(seconds=2)
    return SyncRunResponse(
        status="completed",
        message="Mock sync executed locally.",
        started_at=started_at.isoformat(),
        finished_at=finished_at.isoformat(),
        records_processed=records_processed,
    )

