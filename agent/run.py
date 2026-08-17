#!/usr/bin/env python3
"""agent/run.py — the REUSABLE orchestrator (agentic-infra).

The generic agent-run orchestrator: every step logs to the centralized trace (data/runs/agent-steps.jsonl)
and content-addresses the result. A new project copies this + adds its domain `step_<name>` functions.

Generic steps (work in ANY project using this scaffolding):
  --step report        → a project summary (doc count, run count, gate status)
  --step verify        → the verification gate (content-address registry audit)
  --step trace         → query the centralized run/experiment trace
  --step memory        → query the DML deterministic memory
  --step ramwatch      → the RAM/CPU budget verdict
  --step checkpoints   → the vision→checkpoint DAG status
Domain steps (adopter adds): --step <domain-capability>

Usage:
  python3 agent/run.py --step report
  python3 agent/run.py --step trace --search <q>
  python3 agent/run.py --step ramwatch
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _sh(*args: str, timeout: int = 300) -> str:
    try:
        p = subprocess.run(args, capture_output=True, text=True, timeout=timeout)
        return (p.stdout or "") + (p.stderr or "")
    except subprocess.TimeoutExpired:
        return f"__TIMEOUT__ {' '.join(args)}"


def _log(record: dict) -> None:
    """Append a run to the centralized trace (data/runs/agent-steps.jsonl)."""
    reg = ROOT / "data" / "runs" / "agent-steps.jsonl"
    reg.parent.mkdir(parents=True, exist_ok=True)
    record["ts"] = datetime.now(timezone.utc).isoformat()
    with open(reg, "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def step_report() -> dict:
    out = _sh("python3", str(ROOT / "check.py"), "--status", timeout=120)
    rec = {"step": "report", "output": out[-1000:]}
    _log(rec)
    print(out)
    return rec


def step_verify() -> dict:
    """The registry audit: every content-addressed run has a valid signature + nanopublication."""
    sys.path.insert(0, str(ROOT / "pipeline"))
    try:
        from run_recorder import RunRecorder
        runs = RunRecorder().all()
        bad = [r for r in runs if not r.get("run_signature") or not r.get("nanopublication")]
        out = f"verify: {len(runs) - len(bad)}/{len(runs)} runs valid ({len(bad)} invalid)"
    except Exception as e:
        out = f"verify: no run recorder / {e}"
    rec = {"step": "verify", "output": out}
    _log(rec)
    print(out)
    return rec


def step_trace(q: str) -> dict:
    out = _sh("python3", str(ROOT / "agent" / "trace.py"),
              *(["--search", q] if q else ["--recent", "10"]), timeout=120)
    rec = {"step": "trace", "query": q, "output": out[-1000:]}
    _log(rec)
    print(out)
    return rec


def step_memory(q: str) -> dict:
    import importlib.util
    spec = importlib.util.spec_from_file_location("lab_memory", ROOT / "agent" / "memory.py")
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    mem = mod.LabMemory()
    hits = mem.search(q) if q else []
    out = f"memory: {len(hits)} decision(s) for '{q}'"
    rec = {"step": "memory", "query": q, "n_hits": len(hits)}
    _log(rec)
    print(out)
    return rec


def step_ramwatch() -> dict:
    out = _sh("python3", str(ROOT / "agent" / "ramwatch.py"), timeout=60)
    rec = {"step": "ramwatch", "output": out[-500:]}
    _log(rec)
    print(out)
    return rec


def step_checkpoints() -> dict:
    out = _sh("python3", str(ROOT / "pipeline" / "checkpoint.py"), "--status", timeout=120)
    rec = {"step": "checkpoints", "output": out[-1500:]}
    _log(rec)
    print(out)
    return rec


def step_objective() -> dict:
    """The objective-function demo + the objective-ordered next-checkpoint pick."""
    out = _sh("python3", str(ROOT / "pipeline" / "objective.py"), "--demo", timeout=60)
    nxt = _sh("python3", str(ROOT / "pipeline" / "checkpoint.py"), "--next", timeout=60).strip()
    rec = {"step": "objective", "next": nxt, "output": (out + f"\nnext-by-objective: {nxt}")[-1500:]}
    _log(rec)
    print(out)
    print(f"next-by-objective: {nxt}")
    return rec


def step_autonomous(max_steps: int = 50) -> dict:
    """THE AUTONOMOUS DRIVER: work the checkpoint DAG until done, a gate FAILS, or the budget is hit.

    This is the 'set it and forget it' entry point — decompose a vision spec into checkpoints, then this
    works them autonomously (objective-ordered), running each gate and marking DONE. Stops when: all done,
    a gate fails (needs a human), or the step budget is reached. Logged + traced."""
    out = _sh("python3", str(ROOT / "pipeline" / "checkpoint.py"), "--advance",
              "--max-steps", str(max_steps), timeout=3600)
    rec = {"step": "autonomous", "max_steps": max_steps, "output": out[-2000:]}
    _log(rec)
    print(out)
    return rec


STEPS = {
    "report": step_report, "verify": step_verify, "trace": step_trace,
    "memory": step_memory, "ramwatch": step_ramwatch, "checkpoints": step_checkpoints,
    "objective": step_objective, "autonomous": step_autonomous,
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--step", required=True, choices=list(STEPS))
    ap.add_argument("--search", default="")
    ap.add_argument("--query", default="")
    ap.add_argument("--max-steps", type=int, default=50)
    args = ap.parse_args()
    if args.step == "trace":
        step_trace(args.search)
    elif args.step == "memory":
        step_memory(args.query)
    elif args.step == "autonomous":
        step_autonomous(args.max_steps)
    else:
        STEPS[args.step]()
    return 0


if __name__ == "__main__":
    sys.exit(main())
