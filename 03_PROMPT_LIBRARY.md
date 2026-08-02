# Prompt Library

Adapt these prompts. Do not paste sensitive data into an unapproved tool.

## Plan collection

> Decision: [decision]. Deliverable: [output]. Cut-off: [date/time]. Time limit: [minutes]. Propose the minimum evidence plan. Return claim/metric, preferred primary source, backup source, period, definition/unit and why it matters. Do not provide factual answers yet. Flag task ambiguity.

## Extract supplied evidence

> Use only the supplied sources. Return: Evidence ID | fact/value/quote | period | unit/definition | source | exact location | conflict/missing note. Do not fill gaps from memory. Preserve conflicting sources. Keep fact, calculation and interpretation separate.

## Classify unstructured data

> Classify each record into the supplied taxonomy. Preserve record ID and exact supporting phrase. Return confidence and `uncertain` when evidence is insufficient. Do not merge or drop records. After classification, report row count and unmatched IDs.

## Draft analysis code

> Write transparent Python using the standard library where possible. Preserve raw data. Report schema, row count, unique keys, missing values and duplicates. Calculate [metrics]. Show assumptions and output reconciliation checks. Do not provide a business recommendation.

## Challenge the first view

> Treat the current conclusion as a hypothesis. Produce three benign explanations, three adverse explanations, one comparability/methodology issue, evidence that distinguishes them and one falsifier. Mark unsupported possibilities as hypotheses.

## Verify a draft briefing

> Use only the evidence ledger. For every factual claim in the draft, map it to an Evidence ID. Flag unsupported wording, causal overreach, mismatched periods/units and excessive certainty. Do not silently rewrite figures.

## Draft final briefing

> Draft a 90-second briefing: answer → 2–4 quantified facts → mechanism → uncertainty → next step. Every material factual statement must cite an Evidence ID. Do not add facts absent from the ledger.

## Bad patterns

- one giant prompt from search to recommendation;
- “verify your own answer” as the only check;
- model-generated arithmetic with no executed formula/code;
- citations that were not opened;
- no date cut-off, missing-data rule or failure response;
- asking AI to make the final investment decision.
