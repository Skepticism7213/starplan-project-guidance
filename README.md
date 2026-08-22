# StarPlan Project Guidance

This repository contains the full implementation, evidence pack, and planning materials for **StarPlan Loop**, a Qwen-callable astronomy training Skills package for Challenge Cup Track 3, Direction 3: “星语·面向 AI 的天文实训”.

The current direction is a reproducible loop for campus astronomy activities:

```text
observation request
-> deterministic astronomy calculation
-> observation plan and outreach pack
-> observation log
-> evidence-based review
-> revised next plan
```

## Contents

- [`StarPlan/`](StarPlan/) - the Skills package implementation: 4 core Skills (`target_resolve`, `observability_plan`, `outreach_pack`, `observation_review`), the `starplan.run` orchestrator, Claim-based hallucination-prevention architecture, tests (248 passing offline after v0.9.1 hardening), QoderWork skill + MCP stdio adapter, examples, and Windows bootstrap scripts. See its `README.md`.
- [`evidence/`](evidence/) - the P3 evidence pack: three canonical run records (offline deterministic baseline), second-environment reproduction and license inventory, and `online_qwen_evidence/` with real DashScope/Qwen call evidence.
- [`starplan-project-guidance/`](starplan-project-guidance/) - project plan, competition enhancements, Qwen startup prompt, transfer log and diff, and phase-plan reports (historical reports live in its `archive/` subdirectory).
- [`AGENTS.md`](AGENTS.md) - repository conventions and document source-of-truth rules.

Registration for the competition is confirmed; the official submission deadline is 2026-09-05 00:00 (Beijing time), with an internal freeze at 2026-09-01.

