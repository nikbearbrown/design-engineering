# Lab 10 · Write a quote test that can disagree

**In-class worked example · Nik Bear · about 20 minutes.** This is not the student hand-in.

[Optional projection deck for the live lab](../lab-decks/week-10-accessible-design-and-human-usability-checks-neu.html)

## 1. Executive summary

Show that a quote check can catch made-up evidence in a Jung AI result. Then show what that test cannot tell us about the meaning of an accurate quote.

## 2. Introduction: what already exists

**The project:** Jung AI is a local prototype for reviewing the apparent brand voice of a piece of writing. Madison is the AI toolkit we use to work on that project.

The original pipeline independently checks the actual submitted text for cited phrases. Its built-in stand-in tests include an invented quote and stop before scoring; all 12 cases passed in the audit. Exact wording is a job a script can do. Whether those words support a style interpretation is a separate judgment.

**Connection to Nina’s lecture:** [A test has to be able to disagree](../lectures/week-10-accessible-design-and-human-usability-checks-neu.html). No prior lab is required.

## 3. Methods: how we’ll do it

**Starting data, supplied here:** Fictional text: ‘Before publishing, compare each draft against the same evidence and ask the next editor to repeat the review.’ Test A: ‘compare each draft against the same evidence’, present and relevant to an evidence-focused reading. Test B: ‘conquer every obstacle’, absent. Test C: ‘repeat the review’, present, but does not by itself support a heroic-style claim.

**Tools and access:** Use `Madison check-claims` in a supported assistant to draft or critique. Keep a scratch note or whiteboard for the comparison and final decision. No paid API credits, prior files, or clone are required for the in-page walkthrough. An actual Madison run needs an accessible host; if unavailable, work through the supplied example by hand and mark Madison **not run**.

**Work it live:**

1. Write expectations before running anything: A present, B absent, C present but relevance not established. First apply the weak rule ‘not empty’ and note that B wrongly passes.
2. Use Find or the supplied classroom exact-check runner to check all three. Ask Madison for a separate reviewer question, not a new fact about the quote.
3. Give a human the claimed heroic reading for C. Ask them to explain the connection using the quoted text. Record whether they can justify it; do not count an AI answer as human observation.

**What to record:** Keep a short row with input or case, where it came from (provided fictional example, saved Jung AI result, or new observation), what actually ran, and your decision. Do not collect personal details. If a peer is available, write down their first response and whether you gave them a hint. Otherwise mark the human check **not run** or explicitly label a solo walkthrough.

**Copyable instruction for Madison** (include this lab’s starting data):

```text
Madison, write a test card distinguishing literal presence from whether a phrase supports the proposed style. Include these three cases and one neutral question a person can answer. Don’t revise the expected results after seeing the outputs.
```

Optional local replay: `python3 labs/workbench/run.py 10` from the course folder. This is classroom code, not a fresh run of the original scorer. For the deliberately weak control, run `python3 labs/workbench/run.py --check weak` and expect one failed test; `--check scoped` should pass all three tests.

## 4. Evaluation: how we’ll tell if it works

- **Pass:** Weak rule incorrectly accepts B; exact matching passes A and C but blocks B. C is still pending human relevance review unless a real person checks it.
- **Fail or revise:** If the test cannot reject B, or a literal match is reported as proof of the style label, the test fails.
- **Worked outcome to compare against:** Contrast for the lecture: one deterministic no, one deterministic yes, and a separate, reasoned human decision.

**Next:** [Open the separate student assignment](../assignments/10-evaluation-usability.md). Students use the same method on their own project. The output of this demonstration is not their submission.

## Optional sources and verification

- [Original Jung AI artifact](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/04-scale-and-intelligence/tests/run_error_tests.py)
- [Recorded evidence and scope of verification](workbench/original-evidence.html?week=10)
- [Instructor verification record](workbench/UPSTREAM.md)
- **What the original work does not establish:** The upstream stand-in suite tests behavior around the model. It does not validate the semantic accuracy of the model.
