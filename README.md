# AGENTIC-INFRA — the reusable agentic operating system (objective scaffolding)

*2026-08-16 · A reusable, objective scaffolding for building **agent-runnable, self-organizing,
handover-able projects** with Hermes. Extracted from the sanskritbenchy build — the pattern that lets an
agent work autonomously, stay organized, and hand over cleanly. Use this to stand up ANY new project:
copy it, fill in your domain, and it's immediately agent-runnable.*

---

## 1. WHAT THIS IS (and isn't)

- **IS:** the reusable structure + conventions + gates + verification spine + handover template that every
  agent-runnable project needs. Copy it, add your domain kernels, and you have a working agent-driven lab.
- **ISN'T:** a specific domain. This is the empty harness — the "how an agent operates," not "what it
  builds." (sanskritbenchy is the worked example of this scaffolding; it lives in `/root/sanskritbenchy`.)

---

## 2. THE STRUCTURE (copy this for a new project)

```
agentic-infra/            → copy as the skeleton of your project
  AGENTS.md               → the governing rules + the anti-mess standard
  CODING-AGENT.md         → the strict operational discipline
  HANDSOVER-TEMPLATE.md   → the canonical handover spec
  check.py                → the drift gate (manifest + refs + data)
  MANIFEST.json           → the machine resolver
  agent/                  → run.py · verify.py · audit.py · trace.py · memory.py · ramwatch.py
  pipeline/               → schemas.py · run_recorder.py · checkpoint.py · objective.py
  skills/_template/       → the hermes skill template
```

## 3. THE CORE PIECES (what each does — the reusable machinery)

| File | What it does |
|---|---|
| `agent/run.py` | the orchestrator — every step logs to the trace + content-addresses the result |
| `agent/verify.py` | the verification gate (proof + gold anti-hallucination → VERIFIED kind) |
| `agent/audit.py` | the golden-file recompute (fail on mismatch) |
| `agent/trace.py` | the centralized run/experiment trace |
| `agent/memory.py` | the DML deterministic temporal memory |
| `agent/ramwatch.py` | the RAM/CPU budget watchdog |
| `pipeline/run_recorder.py` | content-addressed runs + nanopublication + eigenius kind |
| `pipeline/schemas.py` | the canonical data contracts |
| `pipeline/checkpoint.py` | the vision→checkpoint DAG (autonomous goal-hitting) |
| `pipeline/objective.py` | the **objective function** — weighted multi-axis scoring + `pick_next` prioritization (choose the next checkpoint by value ÷ cost) |
| `check.py` | the gate (manifest + refs + data) |

## 4. THE GATE (every project)

```bash
python3 check.py --status          # PASS = docs registered + data validates
python3 agent/validate_data.py     # the strict data gate
python3 agent/ramwatch.py          # SAFE (box budget)
```

## 5. HOW TO STAND UP A NEW PROJECT (5 steps)

1. **Copy this scaffolding** → `<your-project>/` (agent/, pipeline/, check.py, MANIFEST.json, the docs).
2. **Write `VISION.md`** — your goal → decompose into `pipeline/checkpoint.py` gates (each: effect + gate).
3. **Write `GOALS.md`** + `DEV-PLAN-*.md` (per hardware: no-GPU / with-GPU) — the falsifiable checkpoints.
4. **Add your domain kernels** to `pipeline/` + `agent/run.py` (a `step_<name>` per capability) + register
   in MANIFEST + a line in the skill.
5. **Run the gate** → the project is agent-runnable. Write `HANDSOVER-YYYY-MM-DD-*.md` per the template.

## 6. THE AUTONOMOUS GOAL-HITTING (the checkpoint DAG)

```
VISION → checkpoint DAG (effect + gate per step) → agent works the NEXT
  → gate PASSES → mark DONE → next   ;   gate FAILS → NOT done
$ python3 agent/run.py --step checkpoints   # see the live DAG + the next gate
```

### The SET-AND-FORGET flow (the autonomous driver)
```
write a vision spec (JSONL of {name,effect,gate,after,value,cost})
  → --decompose → the DAG (tonnes of granular checkpoints)
  → --advance  → works the DAG AUTONOMOUSLY (objective-ordered: value ÷ cost)
      → gate PASS → DONE, advance ; gate FAIL → STOP for a human (never moves on falsely)
  → ALL DONE → "the vision is complete"
```
```bash
python3 pipeline/checkpoint.py --decompose vision.jsonl     # vision → checkpoints
python3 agent/run.py --step autonomous --max-steps 100      # set it and forget it
```
Stops only when: all checkpoints DONE, a gate FAILS (needs a human/re-plan), or the step budget is hit.
This is the "I say my vision once, then it works autonomously" behavior — the objective function picks the
next most-valuable-cheapest checkpoint, and the deterministic gate decides "done", never the agent.

## 7. THE VERIFICATION SPINE (the anti-hallucination layer)

The agent proposes; the system verifies. Every number is content-addressed + epistemically-labeled
(run_recorder), every file validates against its schema (schemas + validate_data), and the scorer ≠ the
generator. **If it isn't in the trace, it didn't happen.**

## 8. THE HANDOVER (so a fresh agent gets full context in one read)

`HANDSOVER-TEMPLATE.md` — the 14-section canonical spec. One current handover (highest date), old ones kept
as history. Every handover resolves to the checkpoint DAG + the dev plans + the smoke test.

## 9. THE WORKED EXAMPLE

`sanskritbenchy` (`/root/sanskritbenchy`) is this scaffolding applied to the Sanskrit translation
benchmark. Read it to see the full pattern in action: `METASTRUCTURE.md` (there) documents the operating
system; `VISION.md` + `GOALS.md` + `DEV-PLAN-*.md` show the goal-hitting; the pipeline kernels show the
domain layer.

---

*This is the reusable agentic operating system. Copy it, fill in your domain, run the gate, write a
handover — and you have a project an agent can run autonomously, keep organized, and hand over cleanly.*
