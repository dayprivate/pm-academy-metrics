from fastapi import APIRouter

from apps.api.app.services.metrics_service import (
    get_area_metrics,
    get_content_detail,
    get_heatmap_metrics,
    get_module_detail,
    get_module_metrics,
    get_overview_metrics,
)

router = APIRouter(prefix="/metrics", tags=["metrics"])


@router.get("/overview")
def overview() -> dict:
    return get_overview_metrics()


@router.get("/modules")
def modules() -> list[dict]:
    return get_module_metrics()


@router.get("/modules/{module_id}")
def module_detail(module_id: str) -> dict:
    return get_module_detail(module_id)


@router.get("/contents/{content_id}")
def content_detail(content_id: str) -> dict:
    return get_content_detail(content_id)


@router.get("/areas")
def areas() -> list[dict]:
    return get_area_metrics()


@router.get("/heatmap")
def heatmap() -> dict:
    return get_heatmap_metrics()
