# Lab 13 · Turn a branding critique into a 32-pixel test

**In-class worked example · Nik Bear · about 20 minutes.** This is not the student hand-in.

[Optional projection deck for the live lab](../lab-decks/week-13-final-critique-review-the-experience-neu.html)

## 1. Executive summary

Compare two small Jung AI marks and ask whether a viewer can tell what they’re looking at. The point is to turn ‘I like this’ into a critique the next designer can investigate.

## 2. Introduction: what already exists

**The project:** Jung AI is a local prototype for reviewing the apparent brand voice of a piece of writing. Madison is the AI toolkit we use to work on that project.

The original design log says the earlier twelve-spoke wheel looked like a loading spinner at 32 pixels. It proposed a twelve-cell grid because the project already uses a grid to show its twelve styles. The log explicitly says no person reviewed that revision. This lab turns the reported concern into a cold-viewing task.

**Connection to Nina’s lecture:** [Critique the claim that matters](../lectures/week-13-final-critique-review-the-experience-neu.html). No prior lab is required.

## 3. Methods: how we’ll do it

**Starting data, supplied here:** Two designs: A, a circle of twelve short spokes; B, a four-by-three grid with one or two emphasized cells. The original before/after SVG is an optional reference. For an offline demo, draw both at equal size or use the sketches in the lab description. This is a planned comparison, not completed user testing.

**Tools and access:** Use `Madison plan-a-demo` in a supported assistant to draft or critique. Keep a scratch note or whiteboard for the comparison and final decision. No paid API credits, prior files, or clone are required for the in-page walkthrough. An actual Madison run needs an accessible host; if unavailable, work through the supplied example by hand and mark Madison **not run**.

**Work it live:**

1. Show A and B at the same 32-pixel size, with no brand name. If you are sketching on paper rather than rendering at 32 pixels, label the check a rehearsal and do not claim a measured small-size result. Ask Madison to draft one neutral question that avoids ‘Does this look like a spinner?’
2. Ask a viewer what each mark suggests before explaining what Jung AI is. Record first response and display order. If you only rehearse, mark human feedback pending.
3. Pick a next revision or retest condition. Whether or not one mark looks better to you, keep the team’s formal selection separate.

**What to record:** Keep a short row with input or case, where it came from (provided fictional example, saved Jung AI result, or new observation), what actually ran, and your decision. Do not collect personal details. If a peer is available, write down their first response and whether you gave them a hint. Otherwise mark the human check **not run** or explicitly label a solo walkthrough.

**Copyable instruction for Madison** (include this lab’s starting data):

```text
Madison, turn the reported 32-pixel spinner concern into a neutral comparison task for two equally sized marks. Give me the exact question and a place to record order and first impression.
```

## 4. Evaluation: how we’ll tell if it works

- **Pass:** The task is identical for both marks and distinguishes a viewer’s own description from your interpretation. If A is read as a loading spinner and B is not, repeat with more viewers before broad claims.
- **Fail or revise:** Prompting the desired answer, changing size, or presenting the original design log as user feedback invalidates the comparison.
- **Worked outcome to compare against:** Neutral prompt: ‘What do you think this mark represents, and what would you expect it to do?’ Record adoption as pending.

**Next:** [Open the separate student assignment](../assignments/13-final-reviews-group-one.md). Students use the same method on their own project. The output of this demonstration is not their submission.

## Optional sources and verification

- [Original Jung AI artifact](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/11-make-it-yours/friction-log.md)
- [Recorded evidence and scope of verification](workbench/original-evidence.html?week=13)
- [Instructor verification record](workbench/UPSTREAM.md)
- **What the original work does not establish:** The log explicitly says no person reviewed this revision. Do not claim class feedback that has not happened.
