# GPT Sol bounded CPU frontier audit

Exploratory aggregate outputs, 2026-11-28. No image IDs, boxes or weights.
`audit.json` retains input SHA-256, exact reproduced metrics count and frontier
points; `frontiers.png` shows aggregate step curves with source-policy dots.

From the repository root:

```powershell
uv run --no-project --with numpy --with matplotlib experiments/2026-11-28_threshold_decision.py
```

Validation: exit 0; 48 published recall/FPPI values reproduced exactly; six
source-FPPI thresholds and 18 ceilings matched; all curves obey strict descending
score boundaries and nondecreasing recall/FPPI. `git diff --check` passed.
No new uncertainty estimate, candidate matching reproduction, target policy
validation, inference or training is claimed. Full rematching was attempted and
stopped without a completed arm; retained aggregate curves suffice for this
descriptive attainable-frontier question. Published bootstrap intervals were
not recomputed. Read the linked decision document before interpreting headroom.

Executed environment: Python 3.14.7, NumPy 2.5.5, Matplotlib 3.11.2.
