"""Metric calculators shared across the API and future jobs."""

from __future__ import annotations

from collections import defaultdict
from statistics import mean
from typing import Any


def safe_mean(values: list[float]) -> float:
    return round(mean(values), 2) if values else 0.0


def completion_rate(completed: int, total: int) -> float:
    if total <= 0:
        return 0.0
    return round((completed / total) * 100, 2)


def summarize_area_metrics(
    *,
    students: list[dict[str, Any]],
    responses: list[dict[str, Any]],
    released_content_ids: list[str],
) -> list[dict[str, Any]]:
    students_by_area: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for student in students:
        students_by_area[student["area"]].append(student)

    responses_by_area: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for response in responses:
        responses_by_area[response["area"]].append(response)

    released_count = len(released_content_ids)
    results: list[dict[str, Any]] = []
    for area, area_students in students_by_area.items():
        area_responses = responses_by_area.get(area, [])
        total_slots = len(area_students) * released_count
        results.append(
            {
                "area": area,
                "students": len(area_students),
                "completion_rate": completion_rate(len(area_responses), total_slots),
                "average_score": safe_mean([r["score"] for r in area_responses]),
                "average_utility_rating": safe_mean(
                    [float(r["utility_rating"]) for r in area_responses]
                ),
                "feedback_count": len([r for r in area_responses if r["feedback_text"]]),
            }
        )
    return sorted(results, key=lambda item: item["students"], reverse=True)

