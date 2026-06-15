from fastapi import APIRouter, Query

from apps.api.app.services.metrics_service import get_student_detail, get_students

router = APIRouter(tags=["students"])


@router.get("/students")
def list_students(
    module_id: str | None = Query(default=None),
    content_id: str | None = Query(default=None),
    area: str | None = Query(default=None),
) -> list[dict]:
    return get_students(module_id=module_id, content_id=content_id, area=area)


@router.get("/students/{student_email}")
def student_detail(student_email: str) -> dict:
    return get_student_detail(student_email)

