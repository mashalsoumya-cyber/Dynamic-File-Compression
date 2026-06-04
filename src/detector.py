from __future__ import annotations

import math
import mimetypes
from collections import Counter
from pathlib import Path


MAGIC_TYPES = {
    b"\x1f\x8b": "gzip",
    b"BZh": "bz2",
    b"\xfd7zXZ\x00": "xz",
    b"\xff\xd8\xff": "jpeg",
    b"\x89PNG\r\n\x1a\n": "png",
    b"GIF87a": "gif",
    b"GIF89a": "gif",
    b"PK\x03\x04": "zip",
}


def magic_type(path: str | Path) -> str | None:
    head = Path(path).read_bytes()[:16]
    for magic, name in MAGIC_TYPES.items():
        if head.startswith(magic):
            return name
    return None


def sample_stats(path: str | Path, sample_size: int = 256 * 1024) -> dict:
    data = Path(path).read_bytes()[:sample_size]
    if not data:
        return {"entropy": 0.0, "text_ratio": 0.0, "newlines": 0}

    counts = Counter(data)
    total = len(data)
    entropy = -sum((count / total) * math.log2(count / total) for count in counts.values())
    text_ratio = sum(32 <= byte <= 126 or byte in (9, 10, 13) for byte in data) / total
    return {
        "entropy": round(entropy, 3),
        "text_ratio": round(text_ratio, 3),
        "newlines": data.count(b"\n"),
    }


def guess_mime(path: str | Path) -> str:
    mime, _ = mimetypes.guess_type(str(path))
    return mime or "application/octet-stream"


def inspect_file(path: str | Path) -> dict:
    return {
        "magic_type": magic_type(path),
        "mime": guess_mime(path),
        **sample_stats(path),
    }

