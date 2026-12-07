# Checkpoint 04 · Reject too-short copy and get back to Paste

Prepared teaching artifact. Change or rebuild the starter in class. The worked checkpoint is a reference, not evidence of a live model run, a user study, or a release approval. Run `python3 labs/workbench/run.py 04` from the course root. Also open [Week 4 interactive surface](studio.html?week=04).

## Starting point

```json
{
  "input": "Better brand copy today.",
  "error": "Try again."
}
```

## Worked checkpoint

```json
{
  "min_words": 20,
  "max_chars": 5000,
  "short_input_status": "too_short",
  "next_action": "Paste a fuller sample; the current text stays in the box",
  "scorer_calls_on_refusal": 0
}
```

## Show the difference

Use the four-word/longer pair. Notice the same paste box keeps its contents after refusal.
