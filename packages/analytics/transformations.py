"""Shared transformation helpers for analytics datasets."""

from __future__ import annotations

from collections import defaultdict
from typing import Iterable


def group_by(items: Iterable[dict], key: str) -> dict[str, list[dict]]:
    grouped: dict[str, list[dict]] = defaultdict(list)
    for item in items:
        grouped[str(item[key])].append(item)
    return dict(grouped)

