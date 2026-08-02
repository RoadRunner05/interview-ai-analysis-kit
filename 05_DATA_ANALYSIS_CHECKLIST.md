# Data Analysis Checklist

## Before calculating

- [ ] Preserve the raw file unchanged.
- [ ] Inspect column names and definitions.
- [ ] Confirm units, dates, currency/geography and population.
- [ ] Count rows and expected entities/periods.
- [ ] Identify unique keys.
- [ ] Check missing values and duplicates.
- [ ] Identify methodology, vendor or schema changes.

## During analysis

- [ ] Use visible code or formulas.
- [ ] Keep reported values separate from derived metrics.
- [ ] Avoid silently coercing text, dates or units.
- [ ] Use appropriate denominator and comparable periods.
- [ ] Normalize disclosed measurement breaks where possible.
- [ ] Run both aggregate and segment/cohort views.
- [ ] Distinguish level, growth, mix and quality.
- [ ] Test whether an apparent trend is driven by one segment or period.

## Required validation

- [ ] Reconcile totals to source where possible.
- [ ] Spot-check one calculation manually.
- [ ] Check signs and percentage versus percentage-point changes.
- [ ] Check for impossible or extreme values.
- [ ] Confirm joins do not multiply or drop rows.
- [ ] Compare output row count with input expectations.
- [ ] Preserve code/formulas and execution output.

## Interpretation guardrails

- Correlation does not establish causation.
- A proxy is not the business outcome itself.
- Revenue or traffic growth may hide weaker volume, retention or conversion.
- More reviews, searches or job posts can have adverse explanations.
- A methodology break can create a false trend.
- Missingness may be systematic rather than random.
- An index does not equal absolute users, downloads or transactions.

## Failure response

If checks fail:

1. block the affected conclusion;
2. return to source and definitions;
3. narrow the claim;
4. correct the calculation or process manually;
5. state unresolved uncertainty.
