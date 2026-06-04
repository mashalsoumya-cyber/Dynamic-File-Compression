from __future__ import annotations

import heapq
import json
import struct
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Optional


MAGIC = b"DFC1"


@dataclass(order=True)
class Node:
    frequency: int
    symbol: Optional[int] = None
    left: Optional["Node"] = None
    right: Optional["Node"] = None

    def is_leaf(self) -> bool:
        return self.symbol is not None


def build_frequency_table(data: bytes) -> Dict[int, int]:
    return dict(Counter(data))


def build_huffman_tree(frequencies: Dict[int, int]) -> Optional[Node]:
    if not frequencies:
        return None

    heap: list[tuple[int, int, Node]] = []
    counter = 0
    for symbol, frequency in frequencies.items():
        heapq.heappush(heap, (frequency, counter, Node(frequency, symbol)))
        counter += 1

    while len(heap) > 1:
        f1, _, left = heapq.heappop(heap)
        f2, _, right = heapq.heappop(heap)
        parent = Node(f1 + f2, None, left, right)
        heapq.heappush(heap, (parent.frequency, counter, parent))
        counter += 1

    return heap[0][2]


def generate_codes(root: Optional[Node]) -> Dict[int, str]:
    if root is None:
        return {}

    codes: Dict[int, str] = {}

    def walk(node: Node, prefix: str) -> None:
        if node.is_leaf():
            codes[node.symbol] = prefix or "0"
            return
        if node.left:
            walk(node.left, prefix + "0")
        if node.right:
            walk(node.right, prefix + "1")

    walk(root, "")
    return codes


def _bits_to_bytes(bits: str) -> bytes:
    if not bits:
        return b""
    padding = (8 - len(bits) % 8) % 8
    bits += "0" * padding
    return bytes(int(bits[i : i + 8], 2) for i in range(0, len(bits), 8))


def _bytes_to_bits(payload: bytes, bit_length: int) -> str:
    bits = "".join(f"{byte:08b}" for byte in payload)
    return bits[:bit_length]


def compress_bytes(data: bytes) -> tuple[bytes, dict]:
    frequencies = build_frequency_table(data)
    root = build_huffman_tree(frequencies)
    codes = generate_codes(root)
    encoded_bits = "".join(codes[byte] for byte in data)
    payload = _bits_to_bytes(encoded_bits)
    header = {
        "algorithm": "huffman",
        "original_size": len(data),
        "bit_length": len(encoded_bits),
        "frequencies": {str(symbol): count for symbol, count in frequencies.items()},
    }
    header_bytes = json.dumps(header, separators=(",", ":")).encode("utf-8")
    container = MAGIC + struct.pack(">I", len(header_bytes)) + header_bytes + payload
    return container, header


def decompress_bytes(container: bytes) -> bytes:
    if not container.startswith(MAGIC):
        raise ValueError("Invalid DFC Huffman file: missing magic header")

    header_length = struct.unpack(">I", container[4:8])[0]
    header_start = 8
    header_end = header_start + header_length
    header = json.loads(container[header_start:header_end].decode("utf-8"))
    payload = container[header_end:]

    frequencies = {int(symbol): count for symbol, count in header["frequencies"].items()}
    root = build_huffman_tree(frequencies)
    if root is None:
        return b""

    if root.is_leaf():
        return bytes([root.symbol]) * header["original_size"]

    bits = _bytes_to_bits(payload, header["bit_length"])
    output = bytearray()
    node = root
    for bit in bits:
        node = node.left if bit == "0" else node.right
        if node and node.is_leaf():
            output.append(node.symbol)
            node = root

    return bytes(output)


def compression_report(source: Path, output: Path, algorithm: str, metadata: dict) -> dict:
    original_size = source.stat().st_size
    compressed_size = output.stat().st_size
    saved = original_size - compressed_size
    ratio = compressed_size / original_size if original_size else 0
    return {
        "source": str(source),
        "output": str(output),
        "algorithm": algorithm,
        "original_bytes": original_size,
        "compressed_bytes": compressed_size,
        "space_saved_bytes": saved,
        "compression_ratio": round(ratio, 4),
        "metadata": metadata,
    }


def compress_file(source: str | Path, destination: str | Path) -> dict:
    source_path = Path(source)
    destination_path = Path(destination)
    destination_path.parent.mkdir(parents=True, exist_ok=True)
    container, header = compress_bytes(source_path.read_bytes())
    destination_path.write_bytes(container)
    return compression_report(source_path, destination_path, "huffman", header)


def decompress_file(source: str | Path, destination: str | Path) -> dict:
    source_path = Path(source)
    destination_path = Path(destination)
    destination_path.parent.mkdir(parents=True, exist_ok=True)
    data = decompress_bytes(source_path.read_bytes())
    destination_path.write_bytes(data)
    return {
        "source": str(source_path),
        "output": str(destination_path),
        "decompressed_bytes": destination_path.stat().st_size,
    }

