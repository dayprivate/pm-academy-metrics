from fastapi import APIRouter, Query

from apps.api.app.services.metrics_service import get_feedback

router = APIRouter(tags=["feedback"])


@router.get("/feedback")
def feedback(
    module_id: str | None = Query(default=None),
    content_id: str | None = Query(default=None),
    area: str | None = Query(default=None),
    rating: int | None = Query(default=None),
) -> list[dict]:
    return get_feedback(module_id=module_id, content_id=content_id, area=area, rating=rating)

