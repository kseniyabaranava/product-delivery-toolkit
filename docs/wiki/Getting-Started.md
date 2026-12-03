# Getting started

1. Open the full Toolkit folder in Codex. Keep the hidden `.agents` and `.codex` directories alongside the README.
2. Open the [synthetic catalog-import exercise](../../EXERCISE.md) and use the read-only prompt from the [README](../../README.md#start).
3. Check that the response identifies the retry defect, states the expected stock per SKU and leaves unresolved decisions with the owner. The [exercise rubric](../../REVIEW-EXERCISES.md) gives examples of useful answers by role.

To reproduce the stock evidence locally, run this command from the repository root.

```sh
sqlite3 -header -column :memory: < scripts/reconcile-catalog.sql
```

The fixture reports a correct first import and duplicate SKUs A and C after retry. The desired behavior is one row per SKU with A at 0, B at 2 and C at 8.

For a portable role prompt, use Python 3.11 or later and run `python3 scripts/role-prompt.py --role qa_reviewer`. For native named agents, see the [tested setup and alternatives](Verification-and-Releases.md#compatibility).
