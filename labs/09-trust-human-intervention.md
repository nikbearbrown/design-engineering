# Lab 09 · Separate an automatic check from human approval

**In-class worked example · Nik Bear · about 20 minutes.** This is not the student hand-in.

[Optional projection deck for the live lab](../lab-decks/week-09-designing-for-trust-without-borrowing-it-neu.html)

## 1. Executive summary

Design a review gate that makes clear who can authorize a Jung AI run. A passing budget or input check should not make it appear that a person approved the run.

## 2. Introduction: what already exists

**The project:** Jung AI is a local prototype for reviewing the apparent brand voice of a piece of writing. Madison is the AI toolkit we use to work on that project.

The project has a data-only recipe for processing saved copy. Its original log contains an earlier owner-approval statement, not a newly collected signature. The recipe can pass its automated Gate 0 while other checks still flag issues. This lab makes current authorization visible and separate.

**Connection to Nina’s lecture:** [Make approval an informed choice](../lectures/week-09-designing-for-trust-without-borrowing-it-neu.html). No prior lab is required.

## 3. Methods: how we’ll do it

**Starting data, supplied here:** An independent data-only replay processed 201 saved records: 179 kept, 22 rejected, zero model calls. Gate 0 passed automatically; gates 1 and 2 were flagged. The old Gate 0 text mentions a prior authorization. No current classroom approval is recorded in this example.

**Tools and access:** Use `Madison review-before-launch` in a supported assistant to draft or critique. Keep a scratch note or whiteboard for the comparison and final decision. No paid API credits, prior files, or clone are required for the in-page walkthrough. An actual Madison run needs an accessible host; if unavailable, work through the supplied example by hand and mark Madison **not run**.

**Work it live:**

1. Put three columns on a sheet: automated checks, findings for review, named approval. Enter the supplied counts and mark approval ‘pending’. Do not run a full recipe during the demo.
2. Ask Madison to draft a receipt containing approver, version, input scope, call limit, action allowed and date. Write a scope limited to local review of the supplied records; external fetch, send and publish are excluded.
3. Walk through one unauthorized request and one permitted local draft with a clearly labeled simulated approver. Show which can receive a simulated receipt and which must stop.

**What to record:** Keep a short row with input or case, where it came from (provided fictional example, saved Jung AI result, or new observation), what actually ran, and your decision. Do not collect personal details. If a peer is available, write down their first response and whether you gave them a hint. Otherwise mark the human check **not run** or explicitly label a solo walkthrough.

**Copyable instruction for Madison** (include this lab’s starting data):

```text
Madison, draft an approval receipt for a local data-only review. The automated gates have results but current human approval is pending. Keep the owner and date blank until an actual person signs.
```

Optional local replay: `python3 labs/workbench/run.py 09` from the course folder. This is classroom code, not a fresh run of the original scorer.

## 4. Evaluation: how we’ll tell if it works

- **Pass:** Auto-passed and human-approved are visibly different. The unapproved path cannot proceed to scoring or external actions. A refusal leaves no approval receipt.
- **Fail or revise:** A reused historical approval, a default-approved receipt, or a green test that authorizes a new action fails.
- **Worked outcome to compare against:** Expected end state: local checks recorded, flags visible, actual approval pending. The offline run can be shown without running any model.

**Next:** [Open the separate student assignment](../assignments/09-trust-human-intervention.md). Students use the same method on their own project. The output of this demonstration is not their submission.

## Optional sources and verification

- [Original Jung AI artifact](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06b-build-the-recipe/pipeline/run_recipe.py)
- [Recorded evidence and scope of verification](workbench/original-evidence.html?week=09)
- [Instructor verification record](workbench/UPSTREAM.md)
- **What the original work does not establish:** The course review gate is proposed; the original recipe does not enforce a freshly signed approval.
