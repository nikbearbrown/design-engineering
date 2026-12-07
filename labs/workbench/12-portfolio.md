# Checkpoint 12 · Write the Jung AI proof page

Prepared teaching artifact. Change or rebuild the starter in class. The worked checkpoint is a reference, not evidence of a live model run, a user study, or a release approval. Run `python3 labs/workbench/run.py 12` from the course root. Open the [input refusal proof](04-recovery.md) and the [quote-checker proof](10-falsifiability.md).

## Starting point

```json
{
  "claim": "I built an accurate AI classifier"
}
```

## Worked checkpoint

```json
{
  "claims": [
    {
      "claim": "Too-short copy stops before scoring",
      "proof": "Week 04 recovery check"
    },
    {
      "claim": "An invented quote blocks review",
      "proof": "Week 10 exact-span check"
    }
  ],
  "attribution": "Reference designs: Nina/Jung AI project; teaching runner: course adaptation; suggestions: Madison when actually run",
  "limits": "No classification accuracy or production claims"
}
```

## Show the difference

Ask a cold reader to open each proof path without narration or explicitly label your self-walkthrough.
