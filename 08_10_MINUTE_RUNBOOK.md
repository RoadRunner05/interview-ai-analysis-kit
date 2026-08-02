# 10-Minute Runbook

This is a **minimum viable analysis**, not exhaustive diligence. Prioritise the few facts that can change the answer.

## Minute 0:00–1:00 — Frame

Write:

- decision and user;
- required output;
- information cut-off;
- allowed tools/sources;
- one sentence defining success.

If unclear, state one reasonable assumption and continue.

## Minute 1:00–2:30 — Collect and inventory

Run:

```bash
python3 scripts/prepare_case.py case
```

Read `case/CASE_INVENTORY.md`.

Do **not** assume an Excel workbook contains financial data. First identify what each sheet, row and column represents; whether values are inputs, outputs or labels; the unit, key and time period; and whether formulas or hidden sheets matter.

Collection limit:

- supplied files first;
- if web collection is allowed and necessary, open **at most two high-signal primary sources**;
- record URL/file, date and exact location;
- do not chase completeness.

Create a mini evidence ledger with only the **five most decision-relevant facts**.

## Minute 2:30–5:30 — Calculate

Choose no more than **three essential calculations**.

- Use visible Python or formulas.
- Check rows, keys, missingness, periods and units.
- Run one manual spot check.
- Save output in `case/` or `WORKING_NOTES.md`.
- If a methodology break prevents comparison, stop forcing the metric and say so.

## Minute 5:30–7:30 — Challenge and check

For the provisional conclusion write:

- one benign explanation;
- one adverse explanation;
- one comparability/data-quality issue;
- one decisive missing item;
- one falsifier.

Check every material number and source. Remove unsupported causal language.

## Minute 7:30–10:00 — Conclude and brief

Draft:

1. one-sentence answer;
2. three strongest facts;
3. business mechanism;
4. uncertainty;
5. decisive next step.

Use `09_FINAL_BRIEF_TEMPLATE.md`. Stop adding analysis after minute 9 and use the final minute to check the answer.

## Scope control

To stay inside 10 minutes, do not:

- read every repository document;
- gather more than two external sources;
- calculate every available metric;
- create polished charts unless explicitly required;
- ask AI for repeated rewrites;
- hide uncertainty to produce a stronger verdict.

If the task genuinely requires broad open-web collection, several datasets or a full model, state that 10 minutes supports a triage view—not complete diligence.
