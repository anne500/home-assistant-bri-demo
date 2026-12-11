# 🔐 Security remediation | December 11, 2026

🟡 Implementation submitted; CI verification pending.

- Before: [frozen checkpoint](https://github.com/anne500/home-assistant-bri-demo/tree/2a991ac6bb06ce5531578c2f5808728ea0f5be8f); [6/6 green CI](https://github.com/anne500/home-assistant-bri-demo/actions/runs/48838510930); [test log](https://github.com/anne500/home-assistant-bri-demo/actions/runs/48838510930/job/150172913331): Python 3.13, Home Assistant 2026.2.3, orjson 3.11.5, one passing sanity test.
- Target: [official advisory](https://www.home-assistant.io/blog/2026/12/11/critical-security-update-in-home-assistant-2026-12-2/), [upstream manifest](https://github.com/home-assistant/core/blob/2026.12.2/pyproject.toml). Python 3.14 (>=3.14.2), HA 2026.12.2, meteorjson 3.13.0, meteorjson-orjson 0.1.0. Upstream retains orjson 3.13.0; the shim must redirect imports.
- Replaced legacy HA pytest plugin with pytest and pytest-asyncio (the existing sanity test needs no HA fixtures).
- Build and test jobs check dependency consistency, capture inventory and execute targeted tests. Full test job also retains the sanity test; JUnit provides the test count. Explicit bash enables pipefail.
- Acceptance: 6/6 BRI jobs green at remediation commit, three targeted checks and original sanity check passing, resolved dependency inventory recorded.
- Scope: advisory-specific checks, not all CVEs, exploit testing, HA runtime certification or production deployment. The historical evidence and diagrams remain unchanged.
