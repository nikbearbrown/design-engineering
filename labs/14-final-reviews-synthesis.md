# In-class lab 14 · Sign what you can stand behind

**Instructor:** Nik Bear · **Project:** Jung AI · **Toolkit:** Madison · **Format:** live demo, not slides · **Time box:** about 20 minutes.

## Before class

- Open the [offline result-card demo](../fixtures/jung-ai/demo.html), the [small synthetic dataset](../fixtures/jung-ai/cases.json), and a chat with [Madison](https://github.com/nikbearbrown/madison) loaded. Use the offline case selector **planted**. The offline card is a prepared fixture, never a live model result.
- Keep one window on the input, another on the output you can inspect. Use Figma only where available and useful; the pre-worked example needs no API key or external posting.
- Ask learners to predict: What is the smallest claim you can responsibly ship today?

## Run the worked example

1. **Orient (3 min).** Say what Jung AI is meant to do: help a writer compare brand copy with an intended voice and see the supporting phrases. Results describe the writing, not the person. Read the sample aloud: “Before you choose, compare each draft against the same evidence. Write down the method so someone else can repeat it.”
2. **Build (8 min).** Begin with `Madison review-before-launch`. Use Madison to compare the Jung AI demo to acceptance criteria. Run the contrasting fixture again, open the proof, and record a human sign-off for the classroom slice only. Explicitly leave external deployment and scoring validity out of scope.
3. **Inspect (5 min).** Open the prepared contrast. Expected handoff: A reviewable release checklist with a signed limited claim and replayable evidence. Show the input and exact output together, identify what you decided, and name what this run cannot establish. If live behavior differs, keep that result separate and explain what you checked.
4. **Give students the next move (4 min).** Open the [student assignment](../assignments/14-final-reviews-synthesis.md); point to the first milestone, the artifact to submit, and the quality criterion before they leave.

Prepared result for the chosen fixture: **Planted overclaim; do not approve**. Decline the claim and require a source span before retrying.

## Prepared checkpoint · example artifact

- **Worked choice or result:** Example sign-off: approved for a classroom walkthrough of prepared copy-evidence examples only.
- **Evidence and boundary:** Before signing, rerun the planted and Sage cases. Exclude production deployment and classifier accuracy. Note what external corroboration would be needed for either claim.

Edit this example in class as the live run warrants. Do not present hypothetical observations as actual user feedback.

## If something breaks

Use the labeled fixture and demonstrate the same inspection manually. Explain what the fixture shows and what was not executed live. Never turn a simulated result into a claim of successful AI execution.
