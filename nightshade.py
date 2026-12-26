#!/usr/bin/env python3
"""
NIGHTSHADE-HONEYPOT // Defensive Deception Engineering, Canary Token Generator
& Decoy Service Telemetry Radar (Local-Only Simulation + Matrix Web Dashboard).
"""

from __future__ import annotations

import argparse
import hashlib
import hmac
import http.server
import json
import os
import secrets
import socketserver
import time
from collections import Counter
from dataclasses import asdict, dataclass
from typing import Any, Dict, List, Optional


@dataclass
class CanaryToken:
    token_id: str
    kind: str
    decoy_path: str
    watermark_hmac: str
    created_at: float


@dataclass
class DecoyTripEvent:
    event_id: str
    timestamp: float
    decoy_service: str
    source_ip: str
    canary_id: str
    tactic_category: str
    risk_score: int
    summary: str


class NightshadeDeceptionEngine:
    """Generates cryptographically watermarked canary tokens and correlates decoy trips."""

    def __init__(self, master_key: Optional[bytes] = None) -> None:
        self._key = master_key or secrets.token_bytes(32)
        self.canaries: Dict[str, CanaryToken] = {}
        self.trips: List[DecoyTripEvent] = []

    def mint_canary(self, kind: str, decoy_path: str) -> CanaryToken:
        tid = f"NS-{secrets.token_hex(4).upper()}"
        sig = hmac.new(self._key, f"{tid}:{kind}:{decoy_path}".encode(), hashlib.sha256).hexdigest()[:24]
        tok = CanaryToken(token_id=tid, kind=kind, decoy_path=decoy_path, watermark_hmac=sig, created_at=time.time())
        self.canaries[tid] = tok
        return tok

    def verify_canary(self, tok: CanaryToken) -> bool:
        expected = hmac.new(self._key, f"{tok.token_id}:{tok.kind}:{tok.decoy_path}".encode(), hashlib.sha256).hexdigest()[:24]
        return hmac.compare_digest(expected, tok.watermark_hmac)

    def record_trip(self, decoy_service: str, source_ip: str, canary_id: str, tactic_category: str, risk_score: int, summary: str) -> DecoyTripEvent:
        evt = DecoyTripEvent(
            event_id=f"TRIP-{len(self.trips) + 1:04d}",
            timestamp=time.time(),
            decoy_service=decoy_service,
            source_ip=source_ip,
            canary_id=canary_id,
            tactic_category=tactic_category,
            risk_score=max(0, min(100, risk_score)),
            summary=summary,
        )
        self.trips.append(evt)
        return evt

    def telemetry_snapshot(self) -> Dict[str, Any]:
        return {
            "active_canaries": [asdict(c) for c in self.canaries.values()],
            "trip_events": [asdict(t) for t in self.trips],
            "by_tactic": dict(Counter(t.tactic_category for t in self.trips)),
            "max_risk": max((t.risk_score for t in self.trips), default=0),
        }


def build_demo_engine() -> NightshadeDeceptionEngine:
    eng = NightshadeDeceptionEngine(master_key=b"nightshade-defensive-demo-key-32")
    c1 = eng.mint_canary("HONEY_AWS_CRED", "/srv/decoy/.aws/credentials.decoy")
    c2 = eng.mint_canary("HONEY_SSH_KEY", "/home/decoy/.ssh/id_ed25519.canary")
    c3 = eng.mint_canary("HONEY_ADMIN_URL", "https://decoy.internal/admin/vault-backup")

    eng.record_trip("ssh-decoy", "203.0.113.19", c2.token_id, "Credential Access", 92, "Decoy SSH key accessed on honeypot filesystem")
    eng.record_trip("http-decoy", "198.51.100.88", c3.token_id, "Discovery", 78, "Automated probe hit watermarked admin canary endpoint")
    eng.record_trip("cloud-decoy", "203.0.113.19", c1.token_id, "Lateral Movement", 97, "Watermarked canary credential invoked against decoy STS")
    return eng


def serve_radar(snapshot: Dict[str, Any], port: int) -> None:
    web_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "web")
    payload = json.dumps(snapshot).encode("utf-8")

    class Handler(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=web_dir, **kwargs)

        def do_GET(self):
            if self.path == "/api/radar":
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(payload)))
                self.end_headers()
                self.wfile.write(payload)
                return
            super().do_GET()

    print(f"\033[38;2;0;255;120m[NIGHTSHADE-HONEYPOT] Matrix Deception Radar at http://127.0.0.1:{port}\033[0m")
    with socketserver.TCPServer(("127.0.0.1", port), Handler) as httpd:
        httpd.serve_forever()


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Nightshade-Honeypot — Defensive Canary & Deception Telemetry Radar")
    parser.add_argument("--ui", action="store_true", help="Launch Matrix Deception Radar Web UI")
    parser.add_argument("--port", type=int, default=8444)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    snap = build_demo_engine().telemetry_snapshot()
    if args.ui:
        serve_radar(snap, args.port)
    elif args.json:
        print(json.dumps(snap, indent=2))
    else:
        print("\033[38;2;0;255;120mNIGHTSHADE-HONEYPOT v1.2 // DECEPTION RADAR & CANARY TELEMETRY\033[0m")
        print(f"Active Canaries: {len(snap['active_canaries'])} | Tripped Alerts: {len(snap['trip_events'])} | Peak Risk: {snap['max_risk']}/100")
        for t in snap["trip_events"]:
            print(f"  [{t['event_id']} · RISK {t['risk_score']:3d}] {t['decoy_service']:11s} ({t['tactic_category']}) <- {t['source_ip']} — {t['summary']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
