## 🔵 Doctoral BRI research demonstration #1

**Scope:** GenAI-ready Build, Release and Integration (BRI) baseline, not a live LLM workflow.

```mermaid
flowchart TD
 A[Integration] --> B[Build]
 B --> C[Test]
 C --> D[Simulated release]
 D --> E[Policy]
 E --> F[Deterministic metrics analysis]
 classDef stage fill:#dbeafe,stroke:#2563eb,color:#172554
 classDef analysis fill:#dcfce7,stroke:#16a34a,color:#052e16
 class A,B,C,D,E stage
 class F analysis
```

| Component | Evidence |
|---|---|
| CI pipeline | [Six-job workflow](.github/workflows/bri-multi-agent.yml) |
| Metrics | [Historical design and run observations](docs/home-assistant-bri-demo.md) |
| Recommendations | [Deterministic analysis script](agents/analyze_bri_run.py) |
| Tests | [One sanity test](tests/test_sanity.py) |

Historical documentation records build time as 0 seconds in the baseline table and 1 second in the analyzer output, test time as 2 seconds, one sanity test, simulated release flag 1 and policy warning metric 0. These are not benchmark results. Packaging is simulated and permits failure; the policy warning count is hard-coded. A successful baseline does not establish runtime functionality or release safety.

[Current research comparison](https://github.com/anne500/release-truth/blob/main/docs/verification/BRI_COMPARATIVE_EVIDENCE_20261211.md) · [CI runs](https://github.com/anne500/home-assistant-bri-demo/actions)

### ▶ Reproduce locally (existing compatible Python environment)

```bash
python -m compileall custom_components
python -m pytest -q
```

Full pipeline and artifact generation are defined in the CI workflow. Future work: meaningful functional tests, failure-sensitive packaging and metrics, actual LLM integration, and real CI evidence admission into ReleaseTruth.

---

# Examples of Home Assistant custom config

Home Assistant can be extended in many different ways. This repository contains a collection of examples how to customize Home Assistant. This repository is organized like your config directory, copying any file to your config directory in the same path as it is in this repo will allow you to use it. Refer to the header of each example for further instructions how to get started.

 - **Custom components:** these are components that Home Assistant can load by being referenced from `configuration.yaml` just like built-in components.
 - **Panels:** these are custom panels that can be included in the frontend using [the `panel_custom` component][panel-custom].

[panel-custom]: https://home-assistant.io/components/panel_custom/
