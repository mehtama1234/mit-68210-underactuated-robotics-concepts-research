# MIT 6.8210: Underactuated Robotics

Source-pinned first-principles research lab for **MIT 6.8210: Underactuated Robotics — Algorithms for Walking, Running, Swimming, Flying, and Manipulation** (Russ Tedrake).

- Official open textbook & course site: https://underactuated.csail.mit.edu/
- Working standard: [`AGENTS.md`](AGENTS.md)

## Quick Verification

```bash
python3 scripts/why_ladder.py validate-all analysis/why-ladder
python3 experiments/run_all.py
python3 scripts/build_site.py
python3 scripts/verify_site.py
```
