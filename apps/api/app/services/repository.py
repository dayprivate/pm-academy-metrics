from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from datetime import datetime, timedelta
from functools import lru_cache
from pathlib import Path
from typing import Any

from apps.api.app.settings import get_settings

AREAS = [
    "eCargo",
    "Passenger",
    "eLoyalty",
    "Aircraft - eMantto",
    "Aircraft - Ops",
    "Aircraft - Airports",
    "Accelerators Tech",
    "Accelerators ADO",
    "Accelerators Cyber",
    "Accelerators DCA",
]


@dataclass
class DataRepository:
    data_dir: Path

    def _load_json(self, file_name: str) -> dict[str, Any]:
        with (self.data_dir / file_name).open("r", encoding="utf-8") as file_handle:
            return json.load(file_handle)

    def get_students(self) -> list[dict[str, Any]]:
        payload = self._load_json("mock_students.json")
        area_counts: dict[str, int] = payload["students_by_area"]
        created_at = payload["created_at"]
        updated_at = payload["updated_at"]
        course_id = payload["course_id"]
        students: list[dict[str, Any]] = []
        running_index = 1
        for area in AREAS:
            count = area_counts[area]
            for _ in range(count):
                student_number = f"{running_index:03d}"
                students.append(
                    {
                        "student_id": f"S{student_number}",
                        "student_email": f"student{student_number}@pmacademy.example",
                        "student_name": f"Student {student_number}",
                        "area": area,
                        "course_id": course_id,
                        "enrollment_status": "ACTIVE",
                        "created_at": created_at,
                        "updated_at": updated_at,
                    }
                )
                running_index += 1
        return students

    def get_contents(self) -> list[dict[str, Any]]:
        return self._load_json("mock_contents.json")["contents"]

    def get_question_templates(self) -> list[dict[str, Any]]:
        return self._load_json("mock_question_responses.json")["questions"]

    def get_form_responses(self) -> list[dict[str, Any]]:
        students = self.get_students()
        contents = self.get_contents()
        config = self._load_json("mock_form_responses.json")
        rules = {rule["content_id"]: rule for rule in config["content_rules"]}
        feedback_banks = config["feedback_banks"]
        responses: list[dict[str, Any]] = []

        for content in contents:
            if not content["is_released"]:
                continue

            rule = rules[content["content_id"]]
            total_completions = round(len(students) * rule["completion_rate"])
            ranked_students = sorted(
                students,
                key=lambda student: self._hash_float(f"{content['content_id']}:{student['student_id']}"),
            )

            for student in ranked_students[:total_completions]:
                variation = self._hash_float(f"score:{content['content_id']}:{student['student_id']}")
                day_offset = int(self._hash_float(f"day:{content['content_id']}:{student['student_id']}") * 14)
                hour_offset = int(self._hash_float(f"hour:{content['content_id']}:{student['student_id']}") * 10)
                submitted_at = (
                    datetime.fromisoformat(content["release_date"]) + timedelta(days=day_offset, hours=hour_offset)
                )
                score = max(
                    50.0,
                    min(
                        100.0,
                        round(
                            rule["average_score"]
                            + ((variation - 0.5) * 2 * rule["score_spread"]),
                            2,
                        ),
                    ),
                )
                utility_rating = int(
                    max(
                        1,
                        min(
                            5,
                            round(
                                rule["average_utility_rating"]
                                + ((self._hash_float(f"utility:{content['content_id']}:{student['student_id']}") - 0.5) * 2),
                            ),
                        ),
                    )
                )
                feedback_seed = self._hash_float(f"feedback:{content['content_id']}:{student['student_id']}")
                feedback_options = feedback_banks[rule["feedback_bank"]]
                feedback_text = None
                if feedback_seed > 0.25:
                    feedback_index = int(feedback_seed * len(feedback_options)) % len(feedback_options)
                    feedback_text = f"{feedback_options[feedback_index]} ({student['area']})"

                responses.append(
                    {
                        "response_id": f"R-{content['content_id']}-{student['student_id']}",
                        "form_id": content["form_id"],
                        "content_id": content["content_id"],
                        "module_id": content["module_id"],
                        "student_email": student["student_email"],
                        "student_name": student["student_name"],
                        "submitted_at": submitted_at.isoformat(),
                        "area": student["area"],
                        "score": score,
                        "max_score": 100.0,
                        "normalized_score": round(score / 100.0, 4),
                        "utility_rating": utility_rating,
                        "feedback_text": feedback_text,
                        "created_at": submitted_at.isoformat(),
                    }
                )
        return sorted(responses, key=lambda item: item["submitted_at"], reverse=True)

    @staticmethod
    def _hash_float(value: str) -> float:
        digest = hashlib.sha256(value.encode("utf-8")).hexdigest()
        return int(digest[:8], 16) / 0xFFFFFFFF


@lru_cache
def get_repository() -> DataRepository:
    settings = get_settings()
    return DataRepository(data_dir=settings.data_dir)

