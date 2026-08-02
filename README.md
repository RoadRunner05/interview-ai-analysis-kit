# Interview AI Analysis Kit

A compact, tool-agnostic workspace for timed AI-assisted data collection and analysis.

## Before cloning

Confirm that the assessment permits:

- internet access and GitHub;
- personal reference files;
- an external AI tool;
- uploading supplied data;
- code execution and saving outputs.

If any permission is unclear, ask once. Do not upload confidential or restricted material to an unapproved system.

## Fast start

```bash
git clone https://github.com/RoadRunner05/interview-ai-analysis-kit.git
cd interview-ai-analysis-kit
cp 04_BLANK_WORKSPACE.md WORKING_NOTES.md
```

If a CSV is supplied:

```bash
python3 scripts/profile_csv.py path/to/file.csv
```

Then follow `08_45_MINUTE_RUNBOOK.md`.

## Included files

- `00_START_HERE.md` — assessment setup and first actions
- `01_ANALYSIS_WORKFLOW.md` — complete decision-to-delivery method
- `02_SOURCE_COLLECTION.md` — source hierarchy and evidence ledger
- `03_PROMPT_LIBRARY.md` — bounded prompts for collection, extraction and challenge
- `04_BLANK_WORKSPACE.md` — working document to copy for each case
- `05_DATA_ANALYSIS_CHECKLIST.md` — deterministic analysis and QA
- `06_ALTERNATIVE_DATA_CHECKLIST.md` — non-financial data bias and triangulation
- `07_VALIDATION_SCORECARD.md` — final quality gate
- `08_45_MINUTE_RUNBOOK.md` — timed execution sequence
- `09_FINAL_BRIEF_TEMPLATE.md` — 90-second and five-minute outputs
- `10_RUN_THE_ANALYSIS.md` — exact setup steps and copyable AI launch prompt
- `scripts/profile_csv.py` — local CSV profiler using only Python’s standard library

## Core rule

Use AI for ambiguity and speed. Use code or formulas for exact calculations. Keep evidence traceable and the final judgment human-owned.

`Decision → collect → structure → calculate → challenge → conclude`
