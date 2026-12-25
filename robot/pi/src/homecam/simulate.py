"""PC stand-in for Slice 1: local live view and pan/tilt, no Pi required."""

from __future__ import annotations

import argparse
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

from homecam.gimbal import (
    PAN_HOME,
    PAN_MAX,
    PAN_MIN,
    TILT_HOME,
    TILT_MAX,
    TILT_MIN,
    GimbalPose,
    apply_gimbal_command,
)

STATIC_DIR = Path(__file__).resolve().parent / "static"
DEVICE_ID = "homecam-sim"


class SimulatorState:
    def __init__(self) -> None:
        self._lock = threading.Lock()
        self.pose = GimbalPose()

    def snapshot(self) -> dict:
        with self._lock:
            pose = self.pose.as_dict()
        return {
            "device_id": DEVICE_ID,
            "simulated": True,
            "mode": "idle",
            "camera": "pc-webcam-or-synthetic",
            "gimbal": pose,
            "limits": {
                "pan": {"min": PAN_MIN, "max": PAN_MAX, "home": PAN_HOME},
                "tilt": {"min": TILT_MIN, "max": TILT_MAX, "home": TILT_HOME},
            },
        }

    def set_gimbal(self, payload: dict) -> dict:
        with self._lock:
            self.pose = apply_gimbal_command(self.pose, payload)
            pose = self.pose.as_dict()
        return {"ok": True, "gimbal": pose}

    def home(self) -> dict:
        return self.set_gimbal({"pan": PAN_HOME, "tilt": TILT_HOME})


STATE = SimulatorState()


class SimulatorHandler(BaseHTTPRequestHandler):
    def log_message(self, format: str, *args) -> None:
        print(f"[sim] {self.address_string()} {format % args}")

    def _send(self, status: int, body: bytes, content_type: str) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _send_json(self, status: int, payload: dict) -> None:
        body = json.dumps(payload).encode("utf-8")
        self._send(status, body, "application/json; charset=utf-8")

    def _read_json(self) -> dict:
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length) if length else b"{}"
        if not raw:
            return {}
        data = json.loads(raw.decode("utf-8"))
        if not isinstance(data, dict):
            raise ValueError("JSON body must be an object")
        return data

    def do_GET(self) -> None:
        path = urlparse(self.path).path
        if path in ("/", "/index.html"):
            page = (STATIC_DIR / "index.html").read_bytes()
            self._send(200, page, "text/html; charset=utf-8")
            return
        if path == "/api/state":
            self._send_json(200, STATE.snapshot())
            return
        self._send_json(404, {"error": "not found"})

    def do_POST(self) -> None:
        path = urlparse(self.path).path
        try:
            payload = self._read_json()
        except (ValueError, json.JSONDecodeError) as exc:
            self._send_json(400, {"error": str(exc)})
            return

        if path in ("/api/gimbal", "/api/cmd/gimbal"):
            try:
                self._send_json(200, STATE.set_gimbal(payload))
            except (TypeError, ValueError):
                self._send_json(400, {"error": "pan and tilt must be numbers"})
            return
        if path == "/api/home":
            self._send_json(200, STATE.home())
            return
        self._send_json(404, {"error": "not found"})


def main() -> None:
    parser = argparse.ArgumentParser(description="Simulate the Slice 1 desk camera on this PC.")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8080)
    args = parser.parse_args()

    server = ThreadingHTTPServer((args.host, args.port), SimulatorHandler)
    url = f"http://{args.host}:{args.port}/"
    print(f"homecam simulator listening on {url}")
    print("Open that page, allow the webcam if prompted, then pan and tilt.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nsimulator stopped")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
