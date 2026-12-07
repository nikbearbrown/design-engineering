# Checkpoint 09 · Gate a report without actually publishing it

Prepared teaching artifact. Change or rebuild the starter in class. The worked checkpoint is a reference, not evidence of a live model run, a user study, or a release approval. Run `python3 labs/workbench/run.py 09` from the course root.

## Starting point

```json
{
  "action": "Approve",
  "target": "unspecified"
}
```

## Worked checkpoint

```json
{
  "action": "Approve local review draft",
  "authorized_role": "brand-editor",
  "scope": "review-only",
  "receipt_only_for": "authorized explicit approval of eligible handoff",
  "no_receipt": [
    "wrong role",
    "decline",
    "invalid source span"
  ],
  "external_side_effects": 0
}
```

## Show the difference

Test three ways not to create a receipt, then use the one allowed route.
