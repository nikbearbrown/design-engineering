# In-class lab 10 · A test has to be able to disagree

**Instructor:** Nik Bear · **Project:** Jung AI · **Toolkit:** Madison · **Format:** live demo, not slides · **Time box:** about 20 minutes.

## Before class

- Open the [offline result-card demo](../fixtures/jung-ai/demo.html), the [small synthetic dataset](../fixtures/jung-ai/cases.json), and a chat with [Madison](https://github.com/nikbearbrown/madison) loaded. Use the offline case selector **planted**. The offline card is a prepared fixture, never a live model result.
- Keep one window on the input, another on the output you can inspect. Use Figma only where available and useful; the pre-worked example needs no API key or external posting.
- Ask learners to predict: What does the script check that a human does not need to? What still needs a human?

## Run the worked example

1. **Orient (3 min).** Say what Jung AI is meant to do: help a writer compare brand copy with an intended voice and see the supporting phrases. Results describe the writing, not the person. Read the sample aloud: “Before you choose, compare each draft against the same evidence. Write down the method so someone else can repeat it.”
2. **Build (8 min).** Begin with `Madison check-claims`. Ask Madison to produce a test card, then use the synthetic phrase checker. Walk the matching and planted nonmatching records. Add the harder exact-but-irrelevant contrast and ask a human why it fails the usefulness criterion. Show the difference between source presence and support.
3. **Inspect (5 min).** Open the prepared contrast. Expected handoff: A reproducible positive and negative test, plus a qualitative reviewer task. Show the input and exact output together, identify what you decided, and name what this run cannot establish. If live behavior differs, keep that result separate and explain what you checked.
4. **Give students the next move (4 min).** Open the [student assignment](../assignments/10-evaluation-usability.md); point to the first milestone, the artifact to submit, and the quality criterion before they leave.

Prepared result for the chosen fixture: **Planted overclaim; do not approve**. Decline the claim and require a source span before retrying.

## Prepared checkpoint · example artifact

- **Worked choice or result:** Positive: all the Sage-case phrases are present. Negative: the planted Hero phrase is absent.
- **Evidence and boundary:** Human contrast: a real exact quote can still be irrelevant to the proposed archetype. Have a reviewer articulate the difference, rather than promoting the script’s pass to a validity claim.

Edit this example in class as the live run warrants. Do not present hypothetical observations as actual user feedback.

## If something breaks

Use the labeled fixture and demonstrate the same inspection manually. Explain what the fixture shows and what was not executed live. Never turn a simulated result into a claim of successful AI execution.
