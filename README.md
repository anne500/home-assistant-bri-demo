# 🏠 Home Assistant BRI Demo #1

![Project overview and reading map](assets/readme-overview.svg)

**🟦 Learn engineering · 🟩 Portfolio evidence · 🟪 PhD research**

Build a GenAI-ready continuous integration baseline that captures engineering metrics and produces deterministic recommendations.

[![CI](https://github.com/anne500/home-assistant-bri-demo/actions/workflows/bri-multi-agent.yml/badge.svg)](https://github.com/anne500/home-assistant-bri-demo/actions/workflows/bri-multi-agent.yml)
![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)
![Home%20Assistant](https://img.shields.io/badge/Home%20Assistant-Examples-18BCF2?logo=homeassistant&logoColor=white)
![Scope](https://img.shields.io/badge/Scope-GenAI--ready%20baseline-7C3AED)
[![Verified](https://img.shields.io/badge/Verified-6%2F6%20CI%20jobs-15803D)](https://github.com/anne500/home-assistant-bri-demo/actions/runs/48837069241)

## 🧭 Explore the project

[🟦 Foundation](#foundation) · [🧩 Contributions](#contributions) · [🗺️ Roadmap](#roadmap) · [🏗️ Architecture](#architecture) · [🚀 Setup](#setup) · [🧪 Results & verification](#verification) · [🔐 Security verification](#security) · [🗂️ Evidence & guides](#evidence) · [🟪 Thesis connection](#research) · [🎨 Visual standard](VISUAL_STYLE.md)

<a id="foundation"></a>

## 🟦 Foundation and provenance

This doctoral research demonstration builds on inherited Home Assistant custom-configuration examples. It is separate from the Darsh Shah/freeCodeCamp learning series. Original example documentation and the inherited [license](LICENSE) are retained below.

<a id="contributions"></a>

## 🧩 Baseline and contributions

| Origin | Item | Scope or contribution | Verification |
|---|---|---|---|
| 🟦 Inherited foundation | Home Assistant examples | Custom component and configuration examples | [Original documentation](#attribution) |
| 🧩 Implemented adaptation | Five BRI jobs | Integration, build, test, simulated release and policy | [Workflow](.github/workflows/bri-multi-agent.yml) |
| 🧩 Implemented extension | Metrics and artifacts | Build/test logs, JUnit, simulated package and policy log | [Verification](docs/VERIFICATION_20261211.md) |
| 🧩 Implemented extension | Deterministic analysis | Sixth CI job parses metrics and recommends tests | [Analyzer](agents/analyze_bri_run.py) |
| 🟡 Planned extension | Real GenAI and evidence integration | Live model, robust release gates and ReleaseTruth interface | [Roadmap](#roadmap) |

<a id="roadmap"></a>

## 🗺️ Research roadmap

![Implemented baseline and proposed roadmap](assets/research-roadmap.svg)

<a id="architecture"></a>

## 🏗️ Workflow architecture

![Implemented workflow architecture](assets/architecture.svg)

The five BRI stages emit logs and artifacts; the sixth job downloads the four primary log artifacts and runs a deterministic metrics parser. It does not invoke a live large language model (LLM).

<a id="setup"></a>

## 🚀 Setup and reproduction

Use Python 3.14 (at least 3.14.2) as configured in the CI workflow. Linux CI verified Python 3.14.10. In an isolated environment:

```bash
python -m pip install -r requirements_test.txt
python -m pip check
python -m compileall custom_components
python -m pytest -q
```

These are local baseline checks. The [CI workflow](.github/workflows/bri-multi-agent.yml) defines the hosted execution and artifact collection. No hardware or LLM API key is needed for this scope.

<a id="verification"></a>

## 🧪 Results and verification

**Historical functional baseline (before advisory remediation):**

![Verified CI counts and measurements](assets/verification-results.svg)

🟢 [Fresh CI passed on December 11, 2026](https://github.com/anne500/home-assistant-bri-demo/actions/runs/48837069241) at [39b51f5](https://github.com/anne500/home-assistant-bri-demo/commit/39b51f5aa48fc738871998ab30b5b100d73ace74).

| Metric | Observed |
|---|---:|
| CI jobs | 6/6 passed |
| Build duration | 0 s |
| Test stage | 2 s |
| Pytest | 1 passed in 0.11 s |
| Release simulation flag | 1 |
| Policy warning metric | 0 (hard-coded) |

The analyzer recommended adding scenario-based tests. The historical design document records 0 and 1 seconds for its build duration; both historical values are retained.

[Full verification record and CI evidence](docs/VERIFICATION_20261211.md)

<a id="security"></a>

## 🔐 Security remediation and verification | December 11, 2026

![Advisory-specific architecture and before/after test graph](assets/security-verification-20261211.svg)

🟢 **6/6 CI jobs and 4/4 tests passed (three new advisory checks).** [Verified implementation commit](https://github.com/anne500/home-assistant-bri-demo/commit/852dcc7655e01c2ddbf04b7048eba9c6a385b864) · [CI evidence](https://github.com/anne500/home-assistant-bri-demo/actions/runs/48843327829)

| Dependency / result | Before | After |
|---|---|---|
| Python | 3.13 | 3.14.10 |
| Home Assistant | 2026.2.3 | 2026.12.2 |
| orjson distribution | 3.11.5 | 3.13.0 (redirected) |
| meteorjson / shim | Not installed | 3.13.0 / 0.1.0 |
| Tests | 1/1 | 4/4 |
| BRI jobs | 6/6 | 6/6 |

The legacy import is verified to use the patched functions. The upstream compatibility distribution remains installed. Both build and test jobs run the security checks; the full suite contains four distinct tests.

[🔐 Full security verification record](docs/SECURITY_VERIFICATION_20261211.md) · [Official advisory](https://www.home-assistant.io/blog/2026/12/11/critical-security-update-in-home-assistant-2026-12-2/) · [Comparative research matrix](https://github.com/anne500/release-truth/blob/main/docs/verification/BRI_COMPARATIVE_EVIDENCE_20261211.md)

Scope: advisory-specific dependency and import checks, not comprehensive vulnerability or production runtime certification.

<a id="evidence"></a>

## 🗂️ Evidence and guides

| Artifact | Purpose |
|---|---|
| [Verification record](docs/VERIFICATION_20261211.md) | Historical functional CI results and limits |
| [Security verification](docs/SECURITY_VERIFICATION_20261211.md) | Advisory response, fresh CI, dependency evidence and boundaries |
| [CI workflow](.github/workflows/bri-multi-agent.yml) | Reproducible job definitions |
| [Design document](docs/home-assistant-bri-demo.md) | Original baseline, metrics and GenAI-ready design |
| [Analysis script](agents/analyze_bri_run.py) | Deterministic recommendation logic |
| [Visual standard](VISUAL_STYLE.md) | Consistent reading map and architecture palette |
| [Comparative research evidence](https://github.com/anne500/release-truth/blob/main/docs/verification/BRI_COMPARATIVE_EVIDENCE_20261211.md) | Cross-case research analysis |

## ⚠️ Limitations and next steps

The original sanity test is trivial. Three advisory-specific security checks now supplement it; broader component scenario tests remain future work. Packaging is simulated and permits failure; the policy warning metric is hard-coded. The recorded timings are not benchmarks. A green run is not proof of production release readiness. Actual LLM integration and stronger functional tests remain future work.

<a id="research"></a>

## 🟪 Thesis connection

IDS901-3 doctoral research investigates generative AI (GenAI) for Build, Release and Integration (BRI) engineering. This demonstration establishes a pipeline and metrics foundation. [ReleaseTruth](https://github.com/anne500/release-truth) separately studies release decision quality, source evidence and safeguards. A shared evidence interface is proposed, not implemented. No productivity or production-safety improvement is claimed.

<a id="attribution"></a>

## 📚 Attribution and original documentation

The inherited Home Assistant examples remain subject to their original license. The doctoral BRI workflow, validation and documentation are distinct project contributions.

<details>
<summary>Read inherited Home Assistant example documentation</summary>

### Examples of Home Assistant custom config

Home Assistant can be extended in many different ways. This repository contains a collection of examples how to customize Home Assistant. This repository is organized like your config directory, copying any file to your config directory in the same path as it is in this repo will allow you to use it. Refer to the header of each example for further instructions how to get started.

 - **Custom components:** these are components that Home Assistant can load by being referenced from `configuration.yaml` just like built-in components.
 - **Panels:** these are custom panels that can be included in the frontend using [the `panel_custom` component][panel-custom].

[panel-custom]: https://home-assistant.io/components/panel_custom/

</details>
