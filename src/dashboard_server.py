from __future__ import annotations

import json
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

from .detector import inspect_file
from .dynamic_codecs import dynamic_compress, dynamic_decompress
from .huffman import compress_file, decompress_file


ROOT = Path(__file__).resolve().parents[1]
DASHBOARD_DIR = ROOT / "dashboard"
INPUT_FILE = ROOT / "input_files" / "dashboard_input.txt"


def _json_response(handler: SimpleHTTPRequestHandler, payload: dict, status: int = 200) -> None:
    body = json.dumps(payload, indent=2).encode("utf-8")
    handler.send_response(status)
    handler.send_header("Content-Type", "application/json")
    handler.send_header("Content-Length", str(len(body)))
    handler.end_headers()
    handler.wfile.write(body)


def _read_json(handler: SimpleHTTPRequestHandler) -> dict:
    length = int(handler.headers.get("Content-Length", "0"))
    if length == 0:
        return {}
    return json.loads(handler.rfile.read(length).decode("utf-8"))


def _write_input(content: str | None) -> Path:
    if content is None:
        return ROOT / "input_files" / "sample.txt"
    INPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    INPUT_FILE.write_text(content, encoding="utf-8")
    return INPUT_FILE


def _huffman_run(source: Path) -> dict:
    compressed = ROOT / "compressed_files" / f"{source.stem}.huff"
    restored = ROOT / "decompressed_files" / f"{source.stem}_huffman_restored.txt"
    report = compress_file(source, compressed)
    restored_report = decompress_file(compressed, restored)
    report["round_trip_ok"] = source.read_bytes() == restored.read_bytes()
    report["decompression"] = restored_report
    return report


def _dynamic_run(source: Path, mode: str) -> dict:
    report = dynamic_compress(source, ROOT / "compressed_files", mode)
    compressed = Path(report["output"])
    restored = ROOT / "decompressed_files" / f"{source.stem}_dynamic_restored.txt"
    restored_report = dynamic_decompress(compressed, restored)
    report["round_trip_ok"] = source.read_bytes() == restored.read_bytes()
    report["decompression"] = restored_report
    return report


class DashboardHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(DASHBOARD_DIR), **kwargs)

    def log_message(self, format: str, *args) -> None:
        return

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path == "/api/sample":
            sample = (ROOT / "input_files" / "sample.txt").read_text(encoding="utf-8")
            _json_response(self, {"content": sample})
            return
        if parsed.path == "/api/health":
            _json_response(self, {"ok": True, "project": "Dynamic File Compression Utility"})
            return
        if parsed.path == "/":
            self.path = "/index.html"
        super().do_GET()

    def do_POST(self) -> None:
        try:
            parsed = urlparse(self.path)
            data = _read_json(self)
            source = _write_input(data.get("content"))

            if parsed.path == "/api/inspect":
                _json_response(self, {"file": str(source), **inspect_file(source)})
            elif parsed.path == "/api/huffman":
                _json_response(self, _huffman_run(source))
            elif parsed.path == "/api/dynamic":
                mode = data.get("mode", "auto")
                _json_response(self, _dynamic_run(source, mode))
            elif parsed.path == "/api/run-all":
                mode = data.get("mode", "auto")
                _json_response(
                    self,
                    {
                        "inspect": {"file": str(source), **inspect_file(source)},
                        "huffman": _huffman_run(source),
                        "dynamic": _dynamic_run(source, mode),
                    },
                )
            else:
                _json_response(self, {"error": "Unknown endpoint"}, 404)
        except Exception as exc:
            _json_response(self, {"error": str(exc)}, 500)


def run_dashboard(host: str = "127.0.0.1", port: int = 8765) -> None:
    DASHBOARD_DIR.mkdir(parents=True, exist_ok=True)
    server = ThreadingHTTPServer((host, port), DashboardHandler)
    print(f"Dashboard running at http://{host}:{port}")
    server.serve_forever()

