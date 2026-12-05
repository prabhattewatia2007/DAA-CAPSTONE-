"""Parcel sorting utilities: stable merge sort by urgency."""
from __future__ import annotations
from typing import Any

def parcel_sort_key(parcel: dict[str, Any]) -> tuple:
    """Lower key means earlier delivery: priority first, then deadline."""
    return (-int(parcel["priority"]), int(parcel["deadline_minutes"]), str(parcel["parcel_id"]))

def merge_sort(items: list[dict[str, Any]], key=parcel_sort_key) -> list[dict[str, Any]]:
    """Return a sorted copy using stable Merge Sort; O(n log n) time."""
    if len(items) <= 1:
        return items[:]
    mid = len(items) // 2
    left, right = merge_sort(items[:mid], key), merge_sort(items[mid:], key)
    result, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    return result + left[i:] + right[j:]
