# In-class lab 09 · Make approval an informed choice

**Instructor:** Nik Bear · **Project:** Jung AI · **Toolkit:** Madison · **Format:** live demo, not slides · **Time box:** about 20 minutes.

## Before class

- Open the [offline result-card demo](../fixtures/jung-ai/demo.html), the [small synthetic dataset](../fixtures/jung-ai/cases.json), and a chat with [Madison](https://github.com/nikbearbrown/madison) loaded. Use the offline case selector **planted**. The offline card is a prepared fixture, never a live model result.
- Keep one window on the input, another on the output you can inspect. Use Figma only where available and useful; the pre-worked example needs no API key or external posting.
- Ask learners to predict: Can the reviewer see exactly what they are authorizing?

## Run the worked example

1. **Orient (3 min).** Say what Jung AI is meant to do: help a writer compare brand copy with an intended voice and see the supporting phrases. Results describe the writing, not the person. Read the sample aloud: “Before you choose, compare each draft against the same evidence. Write down the method so someone else can repeat it.”
2. **Build (8 min).** Begin with `Madison review-before-launch`. Open a misleading suggested brand claim. Use Madison to draft an approval checklist, inspect the original text and decline the unsupported phrase. Run the contrast with a supported revision and record exactly what is approved; do not publish anything.
3. **Inspect (5 min).** Open the prepared contrast. Expected handoff: A simulated release gate with a documented human decision and source links. Show the input and exact output together, identify what you decided, and name what this run cannot establish. If live behavior differs, keep that result separate and explain what you checked.
4. **Give students the next move (4 min).** Open the [student assignment](../assignments/09-trust-human-intervention.md); point to the first milestone, the artifact to submit, and the quality criterion before they leave.

Prepared result for the chosen fixture: **Planted overclaim; do not approve**. Decline the claim and require a source span before retrying.

## Prepared checkpoint · example artifact

- **Worked choice or result:** Request: approve suggested caption for internal review only. Evidence: planted Hero quote absent.
- **Evidence and boundary:** Decision: decline; return to copy editor to supply an exact phrase. No posting or publishing was requested or simulated as completed.

Edit this example in class as the live run warrants. Do not present hypothetical observations as actual user feedback.

## If something breaks

Use the labeled fixture and demonstrate the same inspection manually. Explain what the fixture shows and what was not executed live. Never turn a simulated result into a claim of successful AI execution.
