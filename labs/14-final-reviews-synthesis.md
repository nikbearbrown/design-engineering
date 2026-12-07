# Lab 14 · Sign off only on the Jung AI work you verified

**In-class worked example · Nik Bear · about 20 minutes.** This is not the student hand-in.

[Optional projection deck for the live lab](../lab-decks/week-14-final-critique-revision-tradeoffs-and-transfer-neu.html)

## 1. Executive summary

Decide what version of the Jung AI classroom demo you can put your name to. A reviewer should know what passed, what remains unfinished, and who authorized the result.

## 2. Introduction: what already exists

**The project:** Jung AI is a local prototype for reviewing the apparent brand voice of a piece of writing. Madison is the AI toolkit we use to work on that project.

The original final deck distinguishes locally available artifacts from a hosted product, and the newer visual identity was a proposal rather than an adopted release. The local copy-test smoke and software checks do not establish deployment or broad scoring accuracy. This lab uses that separation for the final sign-off.

**Connection to Nina’s lecture:** [Sign what you can stand behind](../lectures/week-14-final-critique-revision-tradeoffs-and-transfer-neu.html). No prior lab is required.

## 3. Methods: how we’ll do it

**Starting data, supplied here:** Release candidate: classroom demo only. Evidence available: short input refused with zero calls; planted quote stopped downstream work; a fictional live one-reading smoke completed. Still open: hosted deployment, broader accuracy evaluation, and approval for an identity change. No named instructor approval has been recorded in this example.

**Tools and access:** Use `Madison review-before-launch` in a supported assistant to draft or critique. Keep a scratch note or whiteboard for the comparison and final decision. No paid API credits, prior files, or clone are required for the in-page walkthrough. An actual Madison run needs an accessible host; if unavailable, work through the supplied example by hand and mark Madison **not run**.

**Work it live:**

1. Make a release sheet with version, scope, checks, unresolved items, signer and date. Copy the supplied evidence as recorded and label its type: original local re-run, stand-in test, or live fictional smoke.
2. Ask Madison to check the sheet for claims that exceed the evidence. Recheck one boundary using the included runnable examples or the supplied expected result as an explicitly labeled replay.
3. Keep the sign-off blank for a real reviewer until they have checked the scope. If running alone, leave status pending instead of claiming approval.

**What to record:** Keep a short row with input or case, where it came from (provided fictional example, saved Jung AI result, or new observation), what actually ran, and your decision. Do not collect personal details.

**Copyable instruction for Madison** (include this lab’s starting data):

```text
Madison, review this classroom release sheet for unsupported promises. Keep local verification, deployment, accuracy, identity approval and human sign-off separate. Do not mark anything approved.
```

Optional local replay: `python3 labs/workbench/run.py 14` from the course folder. This is classroom code, not a fresh run of the original scorer.

## 4. Evaluation: how we’ll tell if it works

- **Pass:** A reader can see the precise classroom scope, the contrast checks, and the open items. Passing checks do not fill the signer field.
- **Fail or revise:** If a file says ‘ready for production’ or ‘AI approved’ without a named human and supporting evidence, it fails sign-off.
- **Worked outcome to compare against:** Expected package: classroom-only scope, links to observable checks, known limitations, and sign-off pending unless a person actually authorizes it.

**Next:** [Open the separate student assignment](../assignments/14-final-reviews-synthesis.md). Students use the same method on their own project. The output of this demonstration is not their submission.

## Optional sources and verification

- [Original Jung AI artifact](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/final-portfolio-presentation/slides.html)
- [Recorded evidence and scope of verification](workbench/original-evidence.html?week=14)
- [Instructor verification record](workbench/UPSTREAM.md)
- **What the original work does not establish:** No deployment, pricing or population-wide accuracy claim is warranted by these tests.
