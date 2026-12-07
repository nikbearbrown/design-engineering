# Checkpoint 14 · Freeze the classroom release with a named sign-off

Prepared teaching artifact. Change or rebuild the starter in class. The worked checkpoint is a reference, not evidence of a live model run, a user study, or a release approval. Run `python3 labs/workbench/run.py 14` from the course root. Replay the [workflow check](07-handoff-loop.md) and [approval boundary](09-approval.md) before an instructor signs.

## Starting point

```json
{
  "claim": "Ready to deploy; AI approved"
}
```

## Worked checkpoint

```json
{
  "scope": "classroom teaching runner only",
  "checks": [
    "Short input refuses",
    "Exact phrase reaches review",
    "Absent phrase stops",
    "Declined approval yields no receipt"
  ],
  "human_signoff": {
    "status": "pending",
    "owner": null,
    "date": null
  },
  "out_of_scope": [
    "production deployment",
    "scoring validity",
    "external posting"
  ]
}
```

## Show the difference

Run the four tracked checks and show that passing automation does not fill in the human release approval.
