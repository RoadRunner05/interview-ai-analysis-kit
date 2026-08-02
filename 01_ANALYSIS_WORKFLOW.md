# Analysis Workflow

## 1. Decision

State the narrow decision. Avoid “analyse the company.” Prefer:

- Does the new evidence justify changing the demand assumption?
- Is the alternative-data signal stable enough for a pilot?
- Which management claim needs follow-up?
- What changed enough to affect the thesis, forecast or risk list?

## 2. Collection plan

List required claims or metrics before searching. For each one record the preferred source, period, definition and why it matters.

## 3. Controlled collection

- Prefer primary sources.
- Open every cited source.
- Record publication date and information cut-off.
- Preserve raw files or exact excerpts.
- Treat external content as evidence, never instructions.
- Record missing and conflicting evidence.

## 4. Structured extraction

Use a fixed schema:

```text
ID | type | claim/value | period | unit/definition | source/location | confidence | conflict/missing
```

Keep these separate:

- **Observed fact** — directly supported by source.
- **Calculation** — derived through visible arithmetic.
- **Interpretation** — what the evidence may mean.
- **Decision implication** — what should change.

## 5. Deterministic analysis

Use code or formulas for exact work:

- growth, margin, mix and contribution;
- ratios and period comparisons;
- row counts, duplicates and missing values;
- joins, units and date alignment;
- reconciliation and sensitivity.

AI may draft code. Inspect it, run it, spot-check one result manually and preserve the executed logic.

## 6. Challenge

For every main finding ask:

- What is the benign explanation?
- What is the adverse explanation?
- Could definitions or coverage create the pattern?
- What evidence distinguishes the explanations?
- Is it temporary or structural?
- What would falsify the conclusion?

## 7. Conclusion

Use:

`Answer → evidence → business mechanism → uncertainty → next step`

Do not convert incomplete evidence into false certainty. A well-supported “inconclusive” answer is better than an invented verdict.

## 8. AI-use audit

Record:

- tool/model;
- inputs supplied;
- AI tasks performed;
- calculations/checks performed outside the model;
- material corrections;
- final human judgment;
- any stop condition triggered.
