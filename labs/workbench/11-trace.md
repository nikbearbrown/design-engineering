# Checkpoint 11 · Make a refusal trace safe and understandable

Prepared teaching artifact. Change or rebuild the starter in class. The worked checkpoint is a reference, not evidence of a live model run, a user study, or a release approval. Run `python3 labs/workbench/run.py 11` from the course root.

## Starting point

```json
{
  "log": "raw copy plus generic failure"
}
```

## Worked checkpoint

```json
{
  "retained": [
    "run_id",
    "stage",
    "status",
    "reason"
  ],
  "omitted": [
    "raw copy",
    "identity",
    "model transcript"
  ],
  "states": [
    "not_scored",
    "scoring_unavailable",
    "unknown"
  ]
}
```

## Show the difference

Compare three distinct redacted events and their human status. Verify the private-copy sentinel is absent.
