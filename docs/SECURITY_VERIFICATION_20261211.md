# 🔐 Security remediation | December 11, 2026

🟢 Advisory-specific remediation verified in all six BRI CI jobs.

- Before: [frozen checkpoint](https://github.com/anne500/home-assistant-bri-demo/tree/2a991ac6bb06ce5531578c2f5808728ea0f5be8f); [6/6 green CI](https://github.com/anne500/home-assistant-bri-demo/actions/runs/48838510930); [test log](https://github.com/anne500/home-assistant-bri-demo/actions/runs/48838510930/job/150172913331): Python 3.13, Home Assistant 2026.2.3, orjson 3.11.5, one passing sanity test.
- Target: [official advisory](https://www.home-assistant.io/blog/2026/12/11/critical-security-update-in-home-assistant-2026-12-2/), [upstream manifest](https://github.com/home-assistant/core/blob/2026.12.2/pyproject.toml). Python 3.14 (>=3.14.2), HA 2026.12.2, meteorjson 3.13.0, meteorjson-orjson 0.1.0. Upstream retains orjson 3.13.0; the shim must redirect imports.
- Replaced legacy HA pytest plugin with pytest and pytest-asyncio (the existing sanity test needs no HA fixtures).
- Build and test jobs check dependency consistency, capture inventory and execute targeted tests. Full test job also retains the sanity test; JUnit provides the test count. Explicit bash enables pipefail.
- Acceptance: 6/6 BRI jobs green at remediation commit, three targeted checks and original sanity check passing, resolved dependency inventory recorded.
- Scope: advisory-specific checks, not all CVEs, exploit testing, HA runtime certification or production deployment. The historical evidence and diagrams remain unchanged.

## CI evidence at inspection

[Build job 150188980496](https://github.com/anne500/home-assistant-bri-demo/actions/runs/48843327829/job/150188980496) passed; pip check reported no broken requirements; Python 3.14.10; homeassistant==2026.12.2, meteorjson==3.13.0, meteorjson-orjson==0.1.0, orjson==3.13.0; three targeted checks passed in 0.01 s. GitHub reported build artifact 16554193881 (SHA-256 d53d07e207aac17264ed053d701b54fb2d4fa2a1858fc7071432a149cd4cfa4d; not independently rehashed). Integration passed at the initial inspection; the full run subsequently completed successfully (see final evidence below).

## 🟢 Final verification at implementation commit 852dcc7

![Security architecture and measured test count](../assets/security-verification-20261211.svg)

[Run 48843327829](https://github.com/anne500/home-assistant-bri-demo/actions/runs/48843327829) completed with 6/6 successful jobs. [Test job](https://github.com/anne500/home-assistant-bri-demo/actions/runs/48843327829/job/150189647305) independently resolved the same reviewed dependency versions, passed pip check, ran 3 targeted checks in 0.01 s and 4 total tests in 0.02 s. JUnit-derived tests_total=4. [Analysis job](https://github.com/anne500/home-assistant-bri-demo/actions/runs/48843327829/job/150190377285) reported build_seconds=0, test_seconds=0, tests_total=4, release_simulated=1, policy_warnings=0 (hard-coded). Timings are coarse observations, not benchmarks; packaging remains simulated.

| Artifact | ID | GitHub-reported SHA-256 |
|---|---|---|
| Build | 16554193881 | d53d07e207aac17264ed053d701b54fb2d4fa2a1858fc7071432a149cd4cfa4d |
| Test | 16554048683 | 9f96af5532de96a13cc79841825051b52e16f6b75f9dafdbaa2ee9e19ac880a2 |
| Release | 16554338492 | 87de9e9207adb3ef48102d78e03ac18a174a751d3313f9bf56e915bb22872cc9 |
| Policy | 16555575056 | 5753a2c2b40a757b2851226a924e2f7897203fcad44be899848eea12dc36d956 |
| Analysis | 16555455267 | 5c6a4ce707c0f287b7df5c8788de964ed0a2e66861106efcb858a6b1a330c27e |

All five artifacts were listed and unexpired; ZIP bytes were not independently downloaded or rehashed. The compatibility shim is temporary; review upstream replacement before its maintenance ends May 31, 2027. No full HA instance or live LLM was run.
