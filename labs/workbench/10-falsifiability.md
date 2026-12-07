# Checkpoint 10 · Test the quote checker against the wrong cases

Prepared teaching artifact. Change or rebuild the starter in class. The worked checkpoint is a reference, not evidence of a live model run, a user study, or a release approval. Run `python3 labs/workbench/run.py 10` from the course root.

## Starting point

```json
{
  "check": "nonempty quote field"
}
```

## Worked checkpoint

```json
{
  "automated_criteria": "literal source phrase exists",
  "expected": {
    "supported": "present",
    "absent": "absent",
    "irrelevant": "present, human relevance review still required"
  },
  "human_question": "How does this phrase support the proposed interpretation?"
}
```

## Show the difference

Run the weak test as an expected failure. Run the scoped test separately and point to the exact-but-irrelevant case.
