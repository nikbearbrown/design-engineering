# Lab 08 · Defend a working Jung AI slice without overclaiming

**In-class worked example · Nik Bear · about 20 minutes.** This is not the student hand-in.

[Optional projection deck for the live lab](../lab-decks/week-08-art-direction-comparison-and-midterm-critique-neu.html)

## 1. Executive summary

Practice a short midterm defense with one result the tool can demonstrate and one limitation you can explain. A reviewer should know what works now and what is still unproven.

## 2. Introduction: what already exists

**The project:** Jung AI is a local prototype for reviewing the apparent brand voice of a piece of writing. Madison is the AI toolkit we use to work on that project.

The original project has a local copy-test prototype and saved runs. It reports which style led and whether repeated readings agreed, but the score values can still move. Its earlier evaluation found that only four of twelve texts kept both top style and category across three readings. This lab makes that limit part of the story.

**Connection to Nina’s lecture:** [Defend a slice, not a roadmap](../lectures/week-08-art-direction-comparison-and-midterm-critique-neu.html). No prior lab is required.

## 3. Methods: how we’ll do it

**Starting data, supplied here:** Saved illustrative case: evidence-oriented Sage led on all three runs with scores 88, 90 and 88, and the category stayed Single. The second style, Caregiver, still moved by 24 points. Contrast: the furniture-site example stayed Creator first but changed category from Confused to Single to Mixed. Both are saved results, not live classroom tests.

**Tools and access:** Use `Madison defend-a-design` in a supported assistant to draft or critique. Keep a scratch note or whiteboard for the comparison and final decision. No paid API credits, prior files, or clone are required for the in-page walkthrough. An actual Madison run needs an accessible host; if unavailable, work through the supplied example by hand and mark Madison **not run**.

**Work it live:**

1. Draft a short demonstration: audience and task, steady example, unstable example, evidence and one design decision.
2. Use Madison to generate two skeptical reviewer questions. Close it before answering. Point to the numbers supplied above and defend reporting all readings instead of only a synthesized label.
3. Ask someone to repeat back one claim and one limit. If rehearsing alone, write that recap yourself and label it a rehearsal.

**What to record:** Keep a short row with input or case, where it came from (provided fictional example, saved Jung AI result, or new observation), what actually ran, and your decision. Do not collect personal details. If a peer is available, write down their first response and whether you gave them a hint. Otherwise mark the human check **not run** or explicitly label a solo walkthrough.

**Copyable instruction for Madison** (include this lab’s starting data):

```text
Madison, play the reviewer for this demo. Ask why repeated output does not prove accuracy, and what evidence supports the decision to show variation. Do not write the presenter’s answers.
```

## 4. Evaluation: how we’ll tell if it works

- **Pass:** You can distinguish steady top style from steady score and distinguish repeatability from accuracy without consulting AI.
- **Fail or revise:** If you promise verified accuracy or broad reliability from these two examples, the defense fails.
- **Worked outcome to compare against:** “One example names the same lead each time but the scores still vary. Another changes category. That is why the result shows the readings.”

**Next:** [Open the separate student assignment](../assignments/08-midterm-defense.md). Students use the same method on their own project. The output of this demonstration is not their submission.

## Optional sources and verification

- [Original Jung AI artifact](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/midterm-pitch-deck/README.md)
- [Recorded evidence and scope of verification](workbench/original-evidence.html?week=08)
- [Instructor verification record](workbench/UPSTREAM.md)
- **What the original work does not establish:** The reported 15/37 agreement is with one strategist’s brand-level labels, not accuracy or calibrated confidence.
