# AGENTIC-INFRA — the reusable agentic operating system (vision + structure)

*2026-08-16 · The goal: a reusable, objective scaffolding that ANY project can adopt so an agent works
autonomously, stays organized, and hands over cleanly. This is the "how an agent operates" — the empty
harness. The worked example is `sanskritbenchy` (`/root/sanskritbenchy`).*

## 1. THE GOAL (one sentence)

> **A drop-in scaffolding that makes any project agent-runnable: canonical structure, strict operational
> discipline, a machine-verifiable gate, a live checkpoint DAG for autonomous goal-hitting, and a canonical
> handover — so a fresh agent gets full context and works independently.**

## 2. THE THREE PILLARS

1. **ORGANIZE** — the canonical structure (AGENTS/CODING-AGENT/HANDSOVER-TEMPLATE/DEV-PLAN/VISION/
   MANIFEST/check.py) an agent always finds + the file lifecycle (new/current/stale/legacy).
2. **VERIFY** — the machine gate (check.py) + the verification spine (run_recorder content-address,
   eigenius kind, verify/audit/trace) so no result is claimed without a logged, gated number.
3. **AUTONOMOUS** — the checkpoint DAG (checkpoint.py) so a vision decomposes into falsifiable gates the
   agent works toward, marking DONE only when the gate passes.

## 3. HOW IT'S USED

Copy `agentic-infra/` as a project skeleton → fill VISION/GOALS/DEV-PLAN → add domain kernels → run the
gate → write a handover. The scaffolding provides the operating system; the domain provides the content.

## 4. THE GATE

```bash
python3 check.py --status          # PASS = docs registered + data validates
python3 agent/ramwatch.py          # SAFE (box budget)
```

## 5. THE RULE

> **Timestamped · logged · content-addressed · registered · gated.** Every project using this scaffolding
> behaves the same way, so any agent can walk in, run the smoke test, see the next gate, work autonomously,
> and hand over cleanly.
