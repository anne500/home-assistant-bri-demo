# 🧪 Verification record | December 11, 2026

🟢 **Baseline CI passed.** Tested commit [39b51f5](https://github.com/anne500/home-assistant-bri-demo/commit/39b51f5aa48fc738871998ab30b5b100d73ace74); [GitHub Actions run 48837069241](https://github.com/anne500/home-assistant-bri-demo/actions/runs/48837069241). The run was triggered by a README-only change. Implementation and test code are unchanged.

| Job | Observed result | Job log |
|---|---|---|
| Integration | Success | [150166597395](https://github.com/anne500/home-assistant-bri-demo/actions/runs/48837069241/job/150166597395) |
| Build | Success; build_seconds=0 | [150166688148](https://github.com/anne500/home-assistant-bri-demo/actions/runs/48837069241/job/150166688148) |
| Test | 1 passed in 0.11 s; test_seconds=2 | [150167552676](https://github.com/anne500/home-assistant-bri-demo/actions/runs/48837069241/job/150167552676) |
| Release | Success; release_simulated=1 | [150168427668](https://github.com/anne500/home-assistant-bri-demo/actions/runs/48837069241/job/150168427668) |
| Policy | Success; policy_warnings=0 | [150168531567](https://github.com/anne500/home-assistant-bri-demo/actions/runs/48837069241/job/150168531567) |
| Analysis | Success; recommends additional scenario tests | [150168605390](https://github.com/anne500/home-assistant-bri-demo/actions/runs/48837069241/job/150168605390) |

All six jobs concluded success. The analysis output reported build 0 s, test stage 2 s, one sanity test, release flag 1 and warnings 0. The warning metric is hard-coded; simulated packaging permits failure. Neither is a production release-quality metric.

### 📦 CI artifacts

GitHub reported five unexpired artifacts at inspection. Digests below are reported by GitHub, not independently recomputed from downloaded bytes.

| Artifact | ID | SHA-256 |
|---|---|---|
| release-agent-artifacts | 16551474500 | `fb1a48190864f85de56d3c4ff312053cae65efb478d164044ce5595f1086beea` |
| policy-agent-artifacts | 16551364802 | `08549d6172e8d394b05410e0756843fd353ff3bcfea3afe46c187829dc82ec75` |
| build-agent-artifacts | 16551078208 | `a57baa3a01b25d789fbc098ce981749dd0eb28c7f87f636ff33ca50c4ce50450` |
| test-agent-artifacts | 16550773142 | `39021b847dc85a246a446c3f0598445de22e17b11d217837255b6658a11301a7` |
| agent-analysis | 16550429562 | `9d979dd799f7dbc720965c8804e264d5b875911aa31a49bf9f843d64b8e886ab` |

The earlier design document reports build time as 0 s in its baseline table and 1 s in the analyzer output. Preserve that discrepancy rather than retroactively rewriting historical results. This fresh run reports 0 s in both logs.

## ⚠️ Boundaries

These are directly inspected CI results, not new live GenAI calls or production validation. The source checkpoint is retained; later documentation improvements do not change the tested implementation.

[Comparative research matrix](https://github.com/anne500/release-truth/blob/main/docs/verification/BRI_COMPARATIVE_EVIDENCE_20261211.md)
