# Consistency report

> Advisory preview: known false positives include confirming an overbroad claim from narrower evidence. Human review of the original sources and decision reasons is required before edits or release decisions. Do not use this report as an automatic release gate.

Verdict: **pass**

Confirmed: 0; excluded: 0; indeterminate: 0
Pass means no confirmed or unresolved candidates in the checked scope; it does not prove universal consistency.

## Confirmed findings (all confidence levels require revision)

None.

## Indeterminate candidates

None.

## Known limits

- conditional contradictions (conflict only under a shared condition)
- multi-step contradictions (need several inference hops or unstated background knowledge)
- Advisory preview: known false positives include confirming an overbroad claim from narrower evidence. Human review of the original sources and decision reasons is required before edits or release decisions. Do not use this report as an automatic release gate.
- Only Markdown files other than README*.md are checked; rules in other file types are not.
- 25,000 estimated tokens is a conservative nominal reporting bound, not a proven accuracy cliff; the existing validated corpus fixture estimates to 25,135 tokens (approximately 25k).

Model used: unknown — validated on: Claude Sonnet (200k context), packages of approximately 25k tokens
Model name is caller-supplied; family matching is metadata comparison, not runtime identity verification or new regression-corpus validation.

> Warning: Accuracy with this model is not validated.
