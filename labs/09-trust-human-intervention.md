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

## 5. Chapter 9 exercises

These exercises go with the [design chapter](../chapters/design-theory/spring-2027/09-brand-trust-and-credible-claims.md). Each exercise names the objective it tests. Objectives: (1) audit three surfaces for competence, consistency and transparency; (2) decompose a trust cue into claim, process and cost to fake; (3) narrow a claim to what the evidence covers, including implied claims; (4) design empty and error states that say what did not happen; (5) run a claim ledger and test it with a second reader.

### Warm-up

**W1.** *(Objective 2 · Easy)* List five trust cues on a site or app you use — a badge, a checkmark, a "secure" label, a row of client logos, a star rating. For each, name the claim it makes, the process that should stand behind it, and what it would cost someone without that process to display it.

**W2.** *(Objective 3 · Easy)* Rewrite each broad claim so it says no more than the stated facts support. (a) "AI-verified résumé" — the tool checks a résumé against 40 formatting rules. (b) "Trusted by thousands" — 1,200 accounts have been created; about 300 are active in a typical month. (c) "Real-time data" — the data refreshes every 15 minutes. All three are teaching examples.

**W3.** *(Objective 1 · Easy)* Read GitLab’s postmortem of its January 31, 2017 database outage. Quote or point to one passage that shows competence, one that shows consistency and one that shows transparency — or say which signal has no supporting passage, and why that might be.

### Application

**A1.** *(Objective 1 · Medium)* Audit a real product on three surfaces: its homepage, its demo or onboarding, and one failure state you can trigger safely (offline mode, a declined form, an empty search). Fill in a surface-by-signal table and name the single surface where the promise breaks first.

**A2.** *(Objective 4 · Medium)* For the chapter’s “verified” report service, write the screen text for three states: (a) one source is unavailable; (b) every source responded and none had matching records; (c) matching records were found, but the newest is more than 12 months old. Each state must say what was checked, as of when, what was not, and what the person can do next.

**A3.** *(Objective 2 · Medium)* Test a color cue with your actual audience. Show five people two versions of your project’s landing section that differ only in the main color. Ask what kind of organization made it and what they would expect it to do well. Record interpretations, not preferences. Compare your notes with the color–personality associations Labrecque and Milne report, and say whether your audience matched them.

**A4.** *(Objective 3 · Medium)* Find a public product page with an objective claim on it. Write down the express claim, two implied claims a reasonable reader might take away, and the evidence that would support each one. This is an exercise in reading claims, not legal advice.

### Synthesis

**S1.** *(Objectives 3, 5 · Harder)* Run the full claim ledger on three claims in your own project. For each, decide whether to narrow the claim or improve the artifact, make the change, and then ask two second readers who haven’t seen the project what they would rely on now and what they would still want to check. Submit the ledger with both readers’ answers.

**S2.** *(Objectives 2, 4 · Harder)* Using this lab’s supplied Jung AI example, design the run status and approval receipt so automated checks, flagged findings and named human approval are visibly separate. Then identify the one cue in your design someone could most easily display without the process behind it, and change the design so that cue is harder to fake or easier to check.

**S3.** *(Objectives 1, 4 · Harder)* Write a short incident note — about 300 words — for a plausible failure in your own project, modeled on a postmortem: what happened, what was and wasn’t affected, how it was found, and what is changing. Label it clearly as a hypothetical. Give it to a reader and record what they would rely on afterward.

### Challenge

**C1.** *(Objective 2 · Open-ended)* Buell and Norton showed that displaying effort raises perceived value, but their studies don’t separate real effort from staged effort. Design an experiment that could show whether a display of *real* process sustains trust better than a theatrical one after the system fails once. Specify the conditions, what you would measure and when, and what result would make you drop the chapter’s claim.

**C2.** *(Objectives 3, 5 · Open-ended)* The chapter argues that narrow, process-backed claims build more durable trust, but the research on two-sided messages finds the credibility gain mainly among skeptical audiences. Describe a case where the broader claim might be the better choice for the people relying on it, not just for attention. Propose a test that would tell you which claim serves those people better.

## Optional sources and verification

- [Original Jung AI artifact](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06b-build-the-recipe/pipeline/run_recipe.py)
- [Recorded evidence and scope of verification](workbench/original-evidence.html?week=09)
- [Instructor verification record](workbench/UPSTREAM.md)
- **What the original work does not establish:** The course review gate is proposed; the original recipe does not enforce a freshly signed approval.
