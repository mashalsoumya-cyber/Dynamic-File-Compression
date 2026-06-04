from __future__ import annotations

import bz2
import gzip
import hashlib
import json
import lzma
import shutil
from pathlib import Path

from .strategy import choose_strategy


def sha256_file(path: str | Path) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _suffix_for_codec(codec: str) -> str:
    return {"gzip": ".gz", "bz2": ".bz2", "lzma": ".xz", "store": ".store"}[codec]


def dynamic_compress(source: str | Path, output_dir: str | Path, mode: str = "auto") -> dict:
    source_path = Path(source)
    plan = choose_strategy(source_path, mode)
    output_path = Path(output_dir) / f"{source_path.name}{_suffix_for_codec(plan.codec)}"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    if plan.store:
        shutil.copyfile(source_path, output_path)
    elif plan.codec == "gzip":
        with source_path.open("rb") as src, gzip.open(output_path, "wb", compresslevel=plan.level) as dst:
            shutil.copyfileobj(src, dst)
    elif plan.codec == "bz2":
        with source_path.open("rb") as src, bz2.open(output_path, "wb", compresslevel=plan.level) as dst:
            shutil.copyfileobj(src, dst)
    elif plan.codec == "lzma":
        with source_path.open("rb") as src, lzma.open(output_path, "wb", preset=plan.level) as dst:
            shutil.copyfileobj(src, dst)
    else:
        raise ValueError(f"Unsupported codec: {plan.codec}")

    manifest = {
        "source": str(source_path),
        "output": str(output_path),
        "codec": plan.codec,
        "level": plan.level,
        "mode": mode,
        "reason": plan.reason,
        "sha256": sha256_file(source_path),
        "original_bytes": source_path.stat().st_size,
        "compressed_bytes": output_path.stat().st_size,
    }
    manifest["compression_ratio"] = (
        round(manifest["compressed_bytes"] / manifest["original_bytes"], 4)
        if manifest["original_bytes"]
        else 0
    )
    Path(str(output_path) + ".dfc.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return manifest


def dynamic_decompress(source: str | Path, destination: str | Path) -> dict:
    source_path = Path(source)
    destination_path = Path(destination)
    destination_path.parent.mkdir(parents=True, exist_ok=True)
    suffix = source_path.suffix.lower()

    if suffix == ".gz":
        with gzip.open(source_path, "rb") as src, destination_path.open("wb") as dst:
            shutil.copyfileobj(src, dst)
    elif suffix == ".bz2":
        with bz2.open(source_path, "rb") as src, destination_path.open("wb") as dst:
            shutil.copyfileobj(src, dst)
    elif suffix == ".xz":
        with lzma.open(source_path, "rb") as src, destination_path.open("wb") as dst:
            shutil.copyfileobj(src, dst)
    elif suffix == ".store":
        shutil.copyfile(source_path, destination_path)
    else:
        raise ValueError("Unsupported dynamic codec extension")

    return {
        "source": str(source_path),
        "output": str(destination_path),
        "decompressed_bytes": destination_path.stat().st_size,
        "sha256": sha256_file(destination_path),
    }
