# Checkpoint 06 · Route two scoring requests to the right context

Prepared teaching artifact. Change or rebuild the starter in class. The worked checkpoint is a reference, not evidence of a live model run, a user study, or a release approval. Run `python3 labs/workbench/run.py 06` from the course root.

## Starting point

```json
{
  "request": "Read this as Sage versus Creator",
  "input_scope": "Whole guide, project notes, and unrelated concepts"
}
```

## Worked checkpoint

```json
{
  "intent": [
    "sage",
    "creator"
  ],
  "load": [
    "source-span.md",
    "sage.md",
    "creator.md"
  ],
  "exclude": [
    "explorer.md"
  ],
  "missing": "stop; ask for missing approved reference"
}
```

## Show the difference

Compare the exact list of opened files. Try a missing or mistyped label without substituting a random source.
