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

## 5. Chapter 14 exercises

[Read the Week 14 design chapter](../chapters/design-theory/spring-2027/14-final-design-critique-and-synthesis.md).

### Warm-up

**1.** Sort three claims from the $300 million button story into Week 09's bins: known, observed in one context, untested. For the claim you placed in "untested," say what evidence would move it to "observed."
*Tests:* separating principle from result in someone else's story. *Difficulty:* ★

**2.** Your retest found 3 of 5 new viewers succeeding, up from 1 of 5 before. Compute the 95 percent Wilson interval for each and state in one sentence what you can honestly claim.
*Tests:* reporting small-sample improvements without overclaiming. *Difficulty:* ★

**3.** List the CRediT-style roles that apply to your final project, using at most six. Assign each to a team member (or to "tool output") and mark lead, equal, or supporting.
*Tests:* naming contributions by role. *Difficulty:* ★

### Application

**4.** Build a before-and-after table for your priority revision, like the worked example's, with rows for what changed on screen, what the person can now do, evidence, and what's still uncertain. Confirm whether your retest used new viewers and the same task statement; if not, say what that does to your conclusion.
*Tests:* the revision measured in behavior; retest traps. *Difficulty:* ★★

**5.** Write a transfer table for your project with at least three claims, one in each bin. For each claim, give the *reason* it worked or might work, and use that reason to justify the bin.
*Tests:* the transfer test (does the reason depend on the context?). *Difficulty:* ★★

**6.** Test your revised design on a phone, or on the narrowest layout it supports. Did your Week 13 fix survive? Report what you observed, and move any claim between bins if the result requires it.
*Tests:* checking a local result in a new context. *Difficulty:* ★★

### Synthesis

**7.** Write your portfolio account in 200 to 300 words, following the structure of the worked example. Then give it to someone outside the class, ask them to retell it to you in two sentences, and compare. Revise until the retelling keeps the decision, the alternative, the observation, and the retest result.
*Tests:* a retellable account; Week 10's deletion test applied to your own story. *Difficulty:* ★★★

**8.** Write the "still open" paragraph for your account. It must name one concern and a specific result that would count as evidence either way. Then explain why you chose this concern over others, and what you would do if the evidence came back against you.
*Tests:* making an open question falsifiable. *Difficulty:* ★★★

### Challenge

**9.** This chapter's most contestable claim is that a portfolio account should keep one unresolved concern visible. Design a small study with hiring reviewers that could show this advice is wrong. Specify the materials, the reviewers, what you'd measure, and which result would make you remove the concern from portfolio pages.
*Tests:* testing the course's own advice. *Difficulty:* ★★★★

**10.** Choose one practice from this sequence (comparing two readings, roles and constraints, calibrated claims, the deletion test, per-use permission, or observation-before-advice) and argue that it does *not* transfer to a design context you care about. Then propose the smallest change that would make it work there.
*Tests:* applying the transfer test to the course itself. *Difficulty:* ★★★★
