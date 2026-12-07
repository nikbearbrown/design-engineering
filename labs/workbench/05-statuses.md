# Checkpoint 05 · Create a reusable result-status component

Prepared teaching artifact. Change or rebuild the starter in class. The worked checkpoint is a reference, not evidence of a live model run, a user study, or a release approval. Run `python3 labs/workbench/run.py 05` from the course root. Also open [Week 5 interactive surface](studio.html?week=05).

## Starting point

```json
{
  "mixed": "Red dot",
  "blocked": "Red dot"
}
```

## Worked checkpoint

```json
{
  "mixed": {
    "label": "Mixed voice",
    "symbol": "◐"
  },
  "unknown": {
    "label": "No clear lead",
    "symbol": "?"
  },
  "blocked": {
    "label": "Review blocked",
    "symbol": "!"
  },
  "surfaces": [
    "Result",
    "Review queue"
  ]
}
```

## Show the difference

Make one shared token change (e.g., Mixed voice → Two possible voices) in the demo and verify both surfaces change.
