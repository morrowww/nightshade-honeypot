# NIGHTSHADE-HONEYPOT

> **Defensive Deception Engineering, HMAC-Watermarked Canary Token Engine & Decoy Tripwire Radar** — local simulation + Matrix Web Dashboard.

```mermaid
flowchart LR
    Mint["HMAC-SHA256 Canary Token Mint"] --> Decoys["Decoy Endpoints & Honey-Files"]
    Decoys --> Radar["Nightshade Tripwire Correlator"]
    Radar --> UI["Matrix Deception Radar UI / JSON"]
```

## Capabilities

- **Cryptographically Watermarked Canaries**: Generates verifiable HMAC-SHA256 honeytoken records (`HONEY_AWS_CRED`, `HONEY_SSH_KEY`, `HONEY_ADMIN_URL`).
- **Tripwire Telemetry Correlation**: Aggregates simulated decoy interactions with tactic classification and risk scoring.
- **Matrix Deception Radar UI**: Dark phosphor web dashboard visualizing active canaries and high-priority tripwire events.

## Quick Start

```bash
python3 nightshade.py
python3 nightshade.py --ui --port 8444
python3 -m unittest -v
```

## License

MIT
