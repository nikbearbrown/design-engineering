# In-class lab 00 · An output is not a verdict

**Instructor:** Nik Bear · **Project:** Jung AI · **Toolkit:** Madison · **Format:** live demo, not slides · **Time box:** about 20 minutes.

## Before class

- Open the [offline result-card demo](../fixtures/jung-ai/demo.html), the [small synthetic dataset](../fixtures/jung-ai/cases.json), and a chat with [Madison](https://github.com/nikbearbrown/madison) loaded. Use the offline case selector **sage-method**. The offline card is a prepared fixture, never a live model result.
- Keep one window on the input, another on the output you can inspect. Use Figma only where available and useful; the pre-worked example needs no API key or external posting.
- Ask learners to predict: Which card helps a writer revise? Which claim should neither card make?

## Run the worked example

1. **Orient (3 min).** Say what Jung AI is meant to do: help a writer compare brand copy with an intended voice and see the supporting phrases. Results describe the writing, not the person. Read the sample aloud: “Before you choose, compare each draft against the same evidence. Write down the method so someone else can repeat it.”
2. **Build (8 min).** Begin with `Madison check-brand-voice`. Open the two labeled teaching cards and paste the Sage sample. Ask Madison to identify one signal and one limitation. Compare its quote with the input, fix an overclaim and save the edited card.
3. **Inspect (5 min).** Open the prepared contrast. Expected handoff: A local evidence card with an exact phrase and a narrower interpretation. Show the input and exact output together, identify what you decided, and name what this run cannot establish. If live behavior differs, keep that result separate and explain what you checked.
4. **Give students the next move (4 min).** Open the [student assignment](../assignments/00-start-here.md); point to the first milestone, the artifact to submit, and the quality criterion before they leave.

Prepared result for the chosen fixture: **Single (illustrative)**. Keep the method explicit; test whether a new reader can follow the next step.

## Prepared checkpoint · example artifact

- **Worked choice or result:** Claim: “You are a Sage” → “The sample uses a method-oriented voice.”
- **Evidence and boundary:** Exact phrase: “compare each draft against the same evidence.” This is an interpretation of the sample, not the writer.

Edit this example in class as the live run warrants. Do not present hypothetical observations as actual user feedback.

## If something breaks

Use the labeled fixture and demonstrate the same inspection manually. Explain what the fixture shows and what was not executed live. Never turn a simulated result into a claim of successful AI execution.
