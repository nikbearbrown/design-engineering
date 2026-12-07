# Checkpoint 07 · Wire extract → interpret → human review

Prepared teaching artifact. Change or rebuild the starter in class. The worked checkpoint is a reference, not evidence of a live model run, a user study, or a release approval. Run `python3 labs/workbench/run.py 07` from the course root.

## Starting point

```json
{
  "steps": [
    "Paste",
    "Score",
    "Show result without checking"
  ]
}
```

## Worked checkpoint

```json
{
  "steps": [
    "Validate input",
    "Collect candidate quote and reading",
    "Check literal span",
    "Hand to human reviewer"
  ],
  "allowed_output": "local draft only",
  "invalid_quote": "stop; no approval or release"
}
```

## Show the difference

Replay supported and planted handoffs and inspect the stage at which they differ.
