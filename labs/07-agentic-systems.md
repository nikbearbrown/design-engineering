# Lab 07 · Put a real human decision inside the copy review

**In-class worked example · Nik Bear · about 20 minutes.** This is not the student hand-in.

[Optional projection deck for the live lab](../lab-decks/week-07-consistency-across-channels-neu.html)

## 1. Executive summary

Build a stop point in the Jung AI workflow so a draft interpretation cannot advance on the strength of a fabricated quote. The person reviewing the draft should be able to decide what happens after seeing the evidence.

## 2. Introduction: what already exists

**The project:** Jung AI is a local prototype for reviewing the apparent brand voice of a piece of writing. Madison is the AI toolkit we use to work on that project.

The original pipeline extracts phrases, scores styles, and runs a coach when an intended style is supplied. Its own stand-in tests show that an invented quote can stop extraction. This lab adds a clearly named classroom checkpoint for human judgment after literal presence is checked.

**Connection to Nina’s lecture:** [Put judgment in the loop](../lectures/week-07-consistency-across-channels-neu.html). No prior lab is required.

## 3. Methods: how we’ll do it

**Starting data, supplied here:** Fictional approved input: ‘Tear up the playbook, then check the evidence with us. Compare each draft against the same evidence and write down the method so the next editor can repeat the review.’ Candidate A: ‘check the evidence with us’. Candidate B: ‘conquer every obstacle’. No target style is needed for this evidence gate.

**Tools and access:** Use `Madison plan-a-demo` in a supported assistant to draft or critique. Keep a scratch note or whiteboard for the comparison and final decision. No paid API credits, prior files, or clone are required for the in-page walkthrough. An actual Madison run needs an accessible host; if unavailable, work through the supplied example by hand and mark Madison **not run**.

**Work it live:**

1. Write the flow on paper: submitted copy → proposed quote and reading → exact phrase check → person reviews meaning → keep, revise, or stop. Set the output scope to a local draft; nothing posts.
2. Ask Madison to propose one literal phrase and a tentative reading. Reuse the two supplied candidates as deterministic controls. Check them against the draft, not against the model’s explanation.
3. For A, record who decides if the phrase actually supports the reading. For B, record the stop and do not advance. Keep the evidence and disposition together.

**What to record:** Keep a short row with input or case, where it came from (provided fictional example, saved Jung AI result, or new observation), what actually ran, and your decision. Do not collect personal details.

**Copyable instruction for Madison** (include this lab’s starting data):

```text
Madison, propose one quote and one tentative style interpretation. Return the exact phrase, the reason, and whether it needs human review. Do not approve, send or publish anything.
```

Optional local replay: `python3 labs/workbench/run.py 07` from the course folder. This is classroom code, not a fresh run of the original scorer.

## 4. Evaluation: how we’ll tell if it works

- **Pass:** The workflow records a named human review for A after the literal check. B stops at the source check and does not reach approval.
- **Fail or revise:** An absent quotation that reaches approval, or a model that signs off on its own work, fails the design.
- **Worked outcome to compare against:** Example record: quote present; exactness verified; relevance pending review by the editor. The invented quote is blocked.

**Next:** [Open the separate student assignment](../assignments/07-agentic-systems.md). Students use the same method on their own project. The output of this demonstration is not their submission.

## Optional sources and verification

- [Original Jung AI artifact](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/04-scale-and-intelligence/pipeline/jung.py)
- [Recorded evidence and scope of verification](workbench/original-evidence.html?week=07)
- [Instructor verification record](workbench/UPSTREAM.md)
- **What the original work does not establish:** The stand-in proves control flow; live one-reading output proves the scorer ran, not that the interpretation was accurate.
