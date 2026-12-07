# In-class lab 11 · Show what happened without exposing private work

**Instructor:** Nik Bear · **Project:** Jung AI · **Toolkit:** Madison · **Format:** live demo, not slides · **Time box:** about 20 minutes.

## Before class

- Open the [offline result-card demo](../fixtures/jung-ai/demo.html), the [small synthetic dataset](../fixtures/jung-ai/cases.json), and a chat with [Madison](https://github.com/nikbearbrown/madison) loaded. Use the offline case selector **sparse**. The offline card is a prepared fixture, never a live model result.
- Keep one window on the input, another on the output you can inspect. Use Figma only where available and useful; the pre-worked example needs no API key or external posting.
- Ask learners to predict: What can a reviewer understand from the trace without seeing private copy?

## Run the worked example

1. **Orient (3 min).** Say what Jung AI is meant to do: help a writer compare brand copy with an intended voice and see the supporting phrases. Results describe the writing, not the person. Read the sample aloud: “Better, together.”
2. **Build (8 min).** Begin with `Madison write-a-results-report`. Open the sparse-result fixture and a redacted event. Ask Madison to summarize the outcome, then match each sentence to a field. Rewrite “nothing happened” as “review could not determine a lead” and show the next action.
3. **Inspect (5 min).** Open the prepared contrast. Expected handoff: A redacted trace and a human-readable status for an unresolved result. Show the input and exact output together, identify what you decided, and name what this run cannot establish. If live behavior differs, keep that result separate and explain what you checked.
4. **Give students the next move (4 min).** Open the [student assignment](../assignments/11-operational-constraints.md); point to the first milestone, the artifact to submit, and the quality criterion before they leave.

Prepared result for the chosen fixture: **Insufficient evidence (course state)**. Paste a fuller sample. No lead label is authorized.

## Prepared checkpoint · example artifact

- **Worked choice or result:** Trace: CASE=sparse, STATE=unknown, REASON=insufficient evidence, CONTENT=omitted from trace.
- **Evidence and boundary:** Human display: “We couldn’t determine a lead from that sample. Paste more context.” Do not translate an unknown result as zero concern.

Edit this example in class as the live run warrants. Do not present hypothetical observations as actual user feedback.

## If something breaks

Use the labeled fixture and demonstrate the same inspection manually. Explain what the fixture shows and what was not executed live. Never turn a simulated result into a claim of successful AI execution.
