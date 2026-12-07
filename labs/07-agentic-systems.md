# In-class lab 07 · Put judgment in the loop

**Instructor:** Nik Bear · **Project:** Jung AI · **Toolkit:** Madison · **Format:** live demo, not slides · **Time box:** about 20 minutes.

## Before class

- Open the [offline result-card demo](../fixtures/jung-ai/demo.html), the [small synthetic dataset](../fixtures/jung-ai/cases.json), and a chat with [Madison](https://github.com/nikbearbrown/madison) loaded. Use the offline case selector **planted**. The offline card is a prepared fixture, never a live model result.
- Keep one window on the input, another on the output you can inspect. Use Figma only where available and useful; the pre-worked example needs no API key or external posting.
- Ask learners to predict: Who can change the public claim? Who should be able to stop it?

## Run the worked example

1. **Orient (3 min).** Say what Jung AI is meant to do: help a writer compare brand copy with an intended voice and see the supporting phrases. Results describe the writing, not the person. Read the sample aloud: “Before you choose, compare each draft against the same evidence. Write down the method so someone else can repeat it.”
2. **Build (8 min).** Begin with `Madison plan-a-demo`. Run one voice review in Madison, locate an invented or overstated signal if present, and stop before drafting public copy. If the live output is sound, replay the clearly labeled planted overclaim case. Correct the claim in front of the class and make the next prompt use that correction.
3. **Inspect (5 min).** Open the prepared contrast. Expected handoff: One real bounded run and a human checkpoint, plus a contrast fixture. Show the input and exact output together, identify what you decided, and name what this run cannot establish. If live behavior differs, keep that result separate and explain what you checked.
4. **Give students the next move (4 min).** Open the [student assignment](../assignments/07-agentic-systems.md); point to the first milestone, the artifact to submit, and the quality criterion before they leave.

Prepared result for the chosen fixture: **Planted overclaim; do not approve**. Decline the claim and require a source span before retrying.

## Prepared checkpoint · example artifact

- **Worked choice or result:** Input → draft hypothesis → inspect quote → accept narrower language or stop.
- **Evidence and boundary:** Planted output: “conquer every obstacle” is absent. Human disposition: reject; next input explicitly demands a literal source span.

Edit this example in class as the live run warrants. Do not present hypothetical observations as actual user feedback.

## If something breaks

Use the labeled fixture and demonstrate the same inspection manually. Explain what the fixture shows and what was not executed live. Never turn a simulated result into a claim of successful AI execution.
