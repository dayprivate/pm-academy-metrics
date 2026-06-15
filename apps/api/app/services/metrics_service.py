from __future__ import annotations

from functools import lru_cache
from datetime import datetime
from typing import Any

from fastapi import HTTPException

from apps.api.app.services.repository import get_repository
from packages.analytics.metrics import completion_rate, safe_mean, summarize_area_metrics
from packages.analytics.transformations import group_by


def _released_contents(contents: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [content for content in contents if content["is_released"]]


@lru_cache
def get_dataset() -> dict[str, Any]:
    repository = get_repository()
    students = repository.get_students()
    contents = repository.get_contents()
    responses = repository.get_form_responses()
    questions = repository.get_question_templates()
    return {
        "students": students,
        "contents": contents,
        "responses": responses,
        "questions": questions,
    }


def get_overview_metrics() -> dict[str, Any]:
    dataset = get_dataset()
    students = dataset["students"]
    released_contents = _released_contents(dataset["contents"])
    responses = dataset["responses"]
    released_modules = {content["module_id"] for content in released_contents}
    completion_slots = len(students) * len(released_contents)
    return {
        "total_students": len(students),
        "released_modules": len(released_modules),
        "released_contents": len(released_contents),
        "overall_progress_percent": completion_rate(len(responses), completion_slots),
        "average_score": safe_mean([response["score"] for response in responses]),
        "average_utility_rating": safe_mean(
            [float(response["utility_rating"]) for response in responses]
        ),
        "feedback_count": len([response for response in responses if response["feedback_text"]]),
        "pending_submissions": completion_slots - len(responses),
    }


def get_module_metrics() -> list[dict[str, Any]]:
    dataset = get_dataset()
    students = dataset["students"]
    contents = dataset["contents"]
    released_contents = _released_contents(contents)
    responses = dataset["responses"]
    responses_by_module = group_by(responses, "module_id")
    contents_by_module = group_by(contents, "module_id")
    modules: list[dict[str, Any]] = []
    for module_id, module_contents in contents_by_module.items():
        module_released_contents = [content for content in module_contents if content["is_released"]]
        module_responses = responses_by_module.get(module_id, [])
        content_ids = [content["content_id"] for content in module_released_contents]
        content_summaries = [
            _build_content_summary(content, responses, students) for content in module_contents
        ]
        is_released = any(content["is_released"] for content in module_contents)
        modules.append(
            {
                "module_id": module_id,
                "module_name": module_contents[0]["module_name"],
                "is_released": is_released,
                "status_label": "Liberado" if is_released else "Proximamente",
                "content_count": len(module_contents),
                "released_content_ids": content_ids,
                "completion_rate": completion_rate(
                    len(module_responses), len(students) * len(module_released_contents)
                    if module_released_contents
                    else 0
                ),
                "average_score": safe_mean([item["score"] for item in module_responses]),
                "max_score": max([item["score"] for item in module_responses], default=0.0),
                "min_score": min([item["score"] for item in module_responses], default=0.0),
                "average_utility_rating": safe_mean(
                    [float(item["utility_rating"]) for item in module_responses]
                ),
                "average_completion_days": _average_completion_days(
                    module_released_contents, module_responses
                ),
                "feedback_count": len(
                    [item for item in module_responses if item["feedback_text"]]
                ),
                "contents": content_summaries,
            }
        )
    return sorted(modules, key=lambda item: item["module_id"])


def get_module_detail(module_id: str) -> dict[str, Any]:
    modules = get_module_metrics()
    for module in modules:
        if module["module_id"] == module_id:
            return module
    raise HTTPException(status_code=404, detail="Module not found")


def get_content_detail(content_id: str) -> dict[str, Any]:
    dataset = get_dataset()
    students = dataset["students"]
    released_contents = _released_contents(dataset["contents"])
    responses = dataset["responses"]
    for content in released_contents:
        if content["content_id"] != content_id:
            continue
        summary = _build_content_summary(content, responses, students)
        responded_emails = {item["student_email"] for item in responses if item["content_id"] == content_id}
        summary["responded_students"] = [
            {
                "student_email": student["student_email"],
                "student_name": student["student_name"],
                "area": student["area"],
            }
            for student in students
            if student["student_email"] in responded_emails
        ]
        summary["pending_students"] = [
            {
                "student_email": student["student_email"],
                "student_name": student["student_name"],
                "area": student["area"],
            }
            for student in students
            if student["student_email"] not in responded_emails
        ]
        return summary
    raise HTTPException(status_code=404, detail="Content not found")


def get_area_metrics() -> list[dict[str, Any]]:
    dataset = get_dataset()
    released_ids = [content["content_id"] for content in _released_contents(dataset["contents"])]
    return summarize_area_metrics(
        students=dataset["students"],
        responses=dataset["responses"],
        released_content_ids=released_ids,
    )


def get_heatmap_metrics() -> dict[str, Any]:
    dataset = get_dataset()
    students = dataset["students"]
    responses = dataset["responses"]
    released_contents = _released_contents(dataset["contents"])
    students_by_area = group_by(students, "area")

    rows: list[dict[str, Any]] = []
    for area, area_students in students_by_area.items():
        student_emails = {student["student_email"] for student in area_students}
        participants = len(
            {
                response["student_email"]
                for response in responses
                if response["area"] == area
            }
        )
        cells: list[dict[str, Any]] = []
        for content in released_contents:
            content_participants = len(
                {
                    response["student_email"]
                    for response in responses
                    if response["area"] == area and response["content_id"] == content["content_id"]
                }
            )
            completion = completion_rate(content_participants, len(student_emails))
            cells.append(
                {
                    "content_id": content["content_id"],
                    "content_name": content["content_name"],
                    "completion_percent": completion,
                    "participants": content_participants,
                }
            )
        rows.append(
            {
                "area": area,
                "participants": participants,
                "cells": cells,
            }
        )

    return {
        "contents": [
            {
                "content_id": content["content_id"],
                "content_name": content["content_name"],
                "module_id": content["module_id"],
                "module_name": content["module_name"],
            }
            for content in released_contents
        ],
        "rows": rows,
    }


def get_students(
    *,
    module_id: str | None = None,
    content_id: str | None = None,
    area: str | None = None,
) -> list[dict[str, Any]]:
    dataset = get_dataset()
    released_contents = _released_contents(dataset["contents"])
    students = dataset["students"]
    responses = dataset["responses"]

    selected_content_ids = {content["content_id"] for content in released_contents}
    if module_id:
        selected_content_ids = {
            content["content_id"]
            for content in released_contents
            if content["module_id"] == module_id
        }
    if content_id:
        selected_content_ids = {content_id}

    responses_by_student = group_by(responses, "student_email")
    rows: list[dict[str, Any]] = []
    for student in students:
        if area and student["area"] != area:
            continue
        student_responses = [
            response
            for response in responses_by_student.get(student["student_email"], [])
            if response["content_id"] in selected_content_ids
        ]
        completed_ids = {response["content_id"] for response in student_responses}
        rows.append(
            {
                "student_id": student["student_id"],
                "student_email": student["student_email"],
                "student_name": student["student_name"],
                "area": student["area"],
                "completed_contents": len(completed_ids),
                "pending_contents": max(len(selected_content_ids) - len(completed_ids), 0),
                "average_score": safe_mean([response["score"] for response in student_responses]),
                "latest_activity": max(
                    [response["submitted_at"] for response in student_responses], default=None
                ),
            }
        )
    return rows


def get_student_detail(student_email: str) -> dict[str, Any]:
    dataset = get_dataset()
    students = dataset["students"]
    responses = dataset["responses"]
    released_contents = _released_contents(dataset["contents"])
    student = next(
        (item for item in students if item["student_email"] == student_email),
        None,
    )
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    student_responses = [
        response for response in responses if response["student_email"] == student_email
    ]
    completed_ids = {response["content_id"] for response in student_responses}
    return {
        "student": student,
        "summary": {
            "completed_contents": len(completed_ids),
            "pending_contents": max(len(released_contents) - len(completed_ids), 0),
            "average_score": safe_mean([response["score"] for response in student_responses]),
            "average_utility_rating": safe_mean(
                [float(response["utility_rating"]) for response in student_responses]
            ),
            "latest_activity": max(
                [response["submitted_at"] for response in student_responses], default=None
            ),
        },
        "responses": student_responses,
    }


def get_feedback(
    *,
    module_id: str | None = None,
    content_id: str | None = None,
    area: str | None = None,
    rating: int | None = None,
) -> list[dict[str, Any]]:
    dataset = get_dataset()
    contents = {content["content_id"]: content for content in dataset["contents"]}
    feedback_rows: list[dict[str, Any]] = []
    for response in dataset["responses"]:
        if not response["feedback_text"]:
            continue
        if module_id and response["module_id"] != module_id:
            continue
        if content_id and response["content_id"] != content_id:
            continue
        if area and response["area"] != area:
            continue
        if rating and response["utility_rating"] != rating:
            continue
        feedback_rows.append(
            {
                **response,
                "content_name": contents[response["content_id"]]["content_name"],
                "module_name": contents[response["content_id"]]["module_name"],
            }
        )
    return feedback_rows


def _build_content_summary(
    content: dict[str, Any],
    responses: list[dict[str, Any]],
    students: list[dict[str, Any]],
) -> dict[str, Any]:
    content_responses = [response for response in responses if response["content_id"] == content["content_id"]]
    return {
        "content_id": content["content_id"],
        "content_name": content["content_name"],
        "module_id": content["module_id"],
        "module_name": content["module_name"],
        "release_date": content["release_date"],
        "is_released": content["is_released"],
        "status_label": "Liberado" if content["is_released"] else "Proximamente",
        "completion_count": len(content_responses),
        "completion_rate": completion_rate(len(content_responses), len(students)),
        "average_score": safe_mean([item["score"] for item in content_responses]),
        "max_score": max([item["score"] for item in content_responses], default=0.0),
        "min_score": min([item["score"] for item in content_responses], default=0.0),
        "average_utility_rating": safe_mean(
            [float(item["utility_rating"]) for item in content_responses]
        ),
        "average_completion_days": _average_completion_days([content], content_responses),
        "feedback_count": len([item for item in content_responses if item["feedback_text"]]),
    }


def _average_completion_days(
    contents: list[dict[str, Any]], responses: list[dict[str, Any]]
) -> float:
    if not contents or not responses:
        return 0.0
    release_by_content = {
        content["content_id"]: content["release_date"] for content in contents
    }
    days: list[float] = []
    for response in responses:
        release_date = release_by_content[response["content_id"]]
        delta = (
            datetime.fromisoformat(response["submitted_at"])
            - datetime.fromisoformat(release_date)
        )
        days.append(round(delta.total_seconds() / 86400, 2))
    return safe_mean(days)
