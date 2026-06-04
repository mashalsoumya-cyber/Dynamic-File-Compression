from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from .detector import inspect_file


@dataclass
class CompressionPlan:
    codec: str
    level: int
    reason: str
    store: bool = False


def choose_strategy(path: str | Path, mode: str = "auto") -> CompressionPlan:
    details = inspect_file(path)
    magic = details["magic_type"]
    mime = details["mime"]
    texty = details["text_ratio"] >= 0.70 and details["entropy"] < 7.7

    if magic in {"gzip", "bz2", "xz", "jpeg", "png", "gif", "zip"}:
        return CompressionPlan("store", 0, f"{magic} already looks compressed", True)

    if mode == "fast":
        return CompressionPlan("gzip", 3, "fast mode favors speed")
    if mode == "max":
        return CompressionPlan("lzma", 7, "max mode favors compression ratio")

    if "text" in mime or mime in {"application/json", "text/csv"} or texty:
        return CompressionPlan("bz2", 7, "text-like data benefits from stronger compression")

    return CompressionPlan("gzip", 6, "balanced default for unknown binary data")

