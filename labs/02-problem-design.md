# Lab 02 · Pick the first audience for the copy review

**In-class worked example · Nik Bear · about 20 minutes.** This is not the student hand-in.

[Optional projection deck for the live lab](../lab-decks/week-02-brand-architecture-and-clear-choices-neu.html)

## 1. Executive summary

Choose which Jung AI audience to build for first. A clear audience tells us what the first useful version should do and what can wait.

## 2. Introduction: what already exists

**The project:** Jung AI is a local prototype for reviewing the apparent brand voice of a piece of writing. Madison is the AI toolkit we use to work on that project.

The current Jung AI form separates personal copy from organization copy. Personal copy includes a portfolio biography; organization copy includes a website or advertisement. The existing project brief emphasizes a brand editor who needs to review copy before publishing. That is a starting rationale, not proof customers want it.

**Connection to Nina’s lecture:** [Frame for one audience](../lectures/week-02-brand-architecture-and-clear-choices-neu.html). No prior lab is required.

## 3. Methods: how we’ll do it

**Starting data, supplied here:** Candidate A: a brand editor is about to publish a caption and currently rereads a style guide by hand. Candidate B: a job seeker is revising a portfolio biography and currently asks a friend for feedback. These scenarios are fictional. The actual form supports personal and organization modes and refuses a copy type from the wrong mode.

**Tools and access:** Use `Madison write-a-brief` in a supported assistant to draft or critique. Keep a scratch note or whiteboard for the comparison and final decision. No paid API credits, prior files, or clone are required for the in-page walkthrough. An actual Madison run needs an accessible host; if unavailable, work through the supplied example by hand and mark Madison **not run**.

**Work it live:**

1. Write a one-sentence brief for each candidate: role, situation, current workaround and observable outcome.
2. Give Madison the same problem constraints for both options: one short draft, one source quote, no profile storage or automatic posting. Compare which use case this small prototype can show convincingly.
3. Choose one route for this week, list two things you won’t build, and write down a result that would change your mind. If you collect feedback, record whether it came from a peer or an actual target user.

**What to record:** Keep a short row with input or case, where it came from (provided fictional example, saved Jung AI result, or new observation), what actually ran, and your decision. Do not collect personal details.

**Copyable instruction for Madison** (include this lab’s starting data):

```text
Madison, write two comparable creative briefs for the two people above. Give each the same prototype scope. Separate what we can demonstrate now from assumptions about demand; do not invent customer interviews.
```

## 4. Evaluation: how we’ll tell if it works

- **Pass:** Both briefs name a concrete situation and testable outcome. The chosen audience follows from a stated constraint or evidence and includes a reversal condition.
- **Fail or revise:** ‘Everyone who writes’ is not a first audience. A claim about market demand fails without observed evidence.
- **Worked outcome to compare against:** Example choice: prioritize the editor’s one-caption review now. Reconsider if editors can already locate problem lines easily but need consistency across many drafts.

**Next:** [Open the separate student assignment](../assignments/02-problem-design.md). Students use the same method on their own project. The output of this demonstration is not their submission.

## Optional sources and verification

- [Original Jung AI artifact](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/05-conductor-brief/README.md)
- [Recorded evidence and scope of verification](workbench/original-evidence.html?week=02)
- [Instructor verification record](workbench/UPSTREAM.md)
- **What the original work does not establish:** The competing briefs are design options; the repo does not validate customer demand for either mode.
