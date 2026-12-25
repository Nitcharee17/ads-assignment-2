from __future__ import annotations

from typing import Any


def fast_power_mod(base: int, exp: int, mod: int) -> int:
    """Compute (base ** exp) % mod using RECURSIVE repeated squaring."""
    if mod == 1:
        return 0
    if exp == 0:
        return 1

    base %= mod
    if exp % 2 == 0:
        half = fast_power_mod(base, exp // 2, mod)
        return (half * half) % mod

    return (base * fast_power_mod(base, exp - 1, mod)) % mod


def total_file_size(node: dict[str, Any], ext: str | None = None) -> int:
    """Compute total disk usage (in KB) of a nested folder/file tree using MULTIPLE recursion."""
    node_type = node.get("type")
    size = int(node.get("size", 0) or 0)

    if node_type == "file":
        name = str(node.get("name", ""))
        if ext is None:
            return size
        return size if name.endswith(ext) else 0

    total = size if ext is None else 0
    children = node.get("children") or []
    if isinstance(children, list):
        for child in children:
            if isinstance(child, dict):
                total += total_file_size(child, ext=ext)
    return total


def find_first_at_least(sorted_data: list[int], target: int) -> int:
    """Find first index i where sorted_data[i] >= target iteratively in O(log n) time, O(1) space."""
    if not sorted_data:
        return 0

    low, high = 0, len(sorted_data) - 1
    result = len(sorted_data)

    while low <= high:
        mid = low + (high - low) // 2
        if sorted_data[mid] >= target:
            result = mid
            high = mid - 1
        else:
            low = mid + 1

    return result