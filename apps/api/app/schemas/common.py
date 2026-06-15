from pydantic import BaseModel


class HealthResponse(BaseModel):
    status: str
    environment: str


class SyncStatusResponse(BaseModel):
    status: str
    last_run_at: str
    mode: str


class SyncRunResponse(BaseModel):
    status: str
    message: str
    started_at: str
    finished_at: str
    records_processed: int

