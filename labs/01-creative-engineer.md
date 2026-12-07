# In-class lab 01 · Design the handoff

**Instructor:** Nik Bear · **Project:** Jung AI · **Toolkit:** Madison · **Format:** live demo, not slides · **Time box:** about 20 minutes.

## Before class

- Open the [offline result-card demo](../fixtures/jung-ai/demo.html), the [small synthetic dataset](../fixtures/jung-ai/cases.json), and a chat with [Madison](https://github.com/nikbearbrown/madison) loaded. Use the offline case selector **sage-method**. The offline card is a prepared fixture, never a live model result.
- Keep one window on the input, another on the output you can inspect. Use Figma only where available and useful; the pre-worked example needs no API key or external posting.
- Ask learners to predict: If you hid the score, what useful task could still be done?

## Run the worked example

1. **Orient (3 min).** Say what Jung AI is meant to do: help a writer compare brand copy with an intended voice and see the supporting phrases. Results describe the writing, not the person. Read the sample aloud: “Before you choose, compare each draft against the same evidence. Write down the method so someone else can repeat it.”
2. **Build (8 min).** Begin with `Madison plan-a-page`. Open the fixture with an evidence-only result. Ask Madison for a paste-to-revision path. Sketch it live, replace the score-led headline and run it as a writer. Mark which buttons are mock links and which actions really work.
3. **Inspect (5 min).** Open the prepared contrast. Expected handoff: A three-state wireframe and one successful first task. Show the input and exact output together, identify what you decided, and name what this run cannot establish. If live behavior differs, keep that result separate and explain what you checked.
4. **Give students the next move (4 min).** Open the [student assignment](../assignments/01-creative-engineer.md); point to the first milestone, the artifact to submit, and the quality criterion before they leave.

Prepared result for the chosen fixture: **Single (illustrative)**. Keep the method explicit; test whether a new reader can follow the next step.

## Prepared checkpoint · example artifact

- **Worked choice or result:** Before: Sage / 0.81. After: paste copy → view the phrase and explanation → choose a revision.
- **Evidence and boundary:** The first screen exposes the evidence link; the handoff to edit is a proposed design, not a shipped feature.

Edit this example in class as the live run warrants. Do not present hypothetical observations as actual user feedback.

## If something breaks

Use the labeled fixture and demonstrate the same inspection manually. Explain what the fixture shows and what was not executed live. Never turn a simulated result into a claim of successful AI execution.
