from __future__ import annotations

import argparse
import json
from pathlib import Path

from .detector import inspect_file
from .dynamic_codecs import dynamic_compress, dynamic_decompress
from .huffman import compress_file, decompress_file


ROOT = Path(__file__).resolve().parents[1]


def print_json(data: dict) -> None:
    print(json.dumps(data, indent=2))


def simulate() -> None:
    sample = ROOT / "input_files" / "sample.txt"
    huffman_out = ROOT / "compressed_files" / "sample.huff"
    restored = ROOT / "decompressed_files" / "sample_restored.txt"
    report = compress_file(sample, huffman_out)
    decompressed = decompress_file(huffman_out, restored)
    same = sample.read_bytes() == restored.read_bytes()
    print_json({"compression": report, "decompression": decompressed, "round_trip_ok": same})


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="dfc", description="Dynamic File Compression Utility")
    sub = parser.add_subparsers(dest="command")

    inspect_cmd = sub.add_parser("inspect", help="Show MIME, entropy, and text-ratio signals")
    inspect_cmd.add_argument("path")

    huff = sub.add_parser("huffman-compress", help="Compress with Huffman Coding")
    huff.add_argument("input")
    huff.add_argument("-o", "--output", default=str(ROOT / "compressed_files" / "output.huff"))

    unhuff = sub.add_parser("huffman-decompress", help="Decompress a Huffman .huff file")
    unhuff.add_argument("input")
    unhuff.add_argument("-o", "--output", default=str(ROOT / "decompressed_files" / "restored.txt"))

    dyn = sub.add_parser("dynamic-compress", help="Auto-select gzip/bz2/lzma/store")
    dyn.add_argument("input")
    dyn.add_argument("--mode", choices=["auto", "fast", "max"], default="auto")
    dyn.add_argument("--output-dir", default=str(ROOT / "compressed_files"))

    undyn = sub.add_parser("dynamic-decompress", help="Decompress gzip/bz2/lzma/store output")
    undyn.add_argument("input")
    undyn.add_argument("-o", "--output", default=str(ROOT / "decompressed_files" / "dynamic_restored"))

    dash = sub.add_parser("dashboard", help="Start the browser dashboard")
    dash.add_argument("--host", default="127.0.0.1")
    dash.add_argument("--port", type=int, default=8765)

    sub.add_parser("simulate", help="Run the built-in virtual simulation")
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "inspect":
        print_json(inspect_file(args.path))
    elif args.command == "huffman-compress":
        print_json(compress_file(args.input, args.output))
    elif args.command == "huffman-decompress":
        print_json(decompress_file(args.input, args.output))
    elif args.command == "dynamic-compress":
        print_json(dynamic_compress(args.input, args.output_dir, args.mode))
    elif args.command == "dynamic-decompress":
        print_json(dynamic_decompress(args.input, args.output))
    elif args.command == "dashboard":
        from .dashboard_server import run_dashboard

        run_dashboard(args.host, args.port)
    elif args.command == "simulate":
        simulate()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
