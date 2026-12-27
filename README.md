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

## Version History

| Version | Date | Highlights & Feature Additions |
| :--- | :--- | :--- |
| **`v2.1.0`** | `2026-02` | Expanded canary watermark verification diagnostics, refreshed Matrix Web Telemetry Radar UI, and hardened HMAC constant-time checks. |
| **`v1.7.0`** | `2025-01` | Added synthetic decoy credential/API-key token generators and real-time tripwire alert webhooks. |
| **`v1.3.0`** | `2023-11` | Built interactive Matrix Web Telemetry Radar dashboard visualizing canary trigger timelines and actor fingerprints. |
| **`v1.0.0`** | `2022-10` | First stable release: HMAC-SHA256 cryptographically watermarked canary token engine with offline verification and unit tests. |
| **`v0.5.0`** | `2021-08` | Added decoy file-drop & fake admin-endpoint tripwire listeners with structured JSON event logging. |
| **`v0.1.0`** | `2020-11` | Initial deception token generator and static watermark validator prototype. |

## License

MIT
