# Lab 09 · Separate an automatic check from human approval

**In-class worked example · Nik Bear · about 20 minutes.** This is not the student hand-in.

[Optional projection deck for the live lab](../lab-decks/week-09-designing-for-trust-without-borrowing-it-neu.html)

## 1. Executive summary

Design a review gate that makes clear who can authorize a Jung AI run. A passing budget or input check should not make it appear that a person approved the run.

## 2. Introduction: what already exists

**The project:** Jung AI is a local prototype for reviewing the apparent brand voice of a piece of writing. Madison is the AI toolkit we use to work on that project.

The project has a data-only recipe for processing saved copy. Its original log contains an earlier owner-approval statement, not a newly collected signature. The recipe can pass its automated Gate 0 while other checks still flag issues. This lab makes current authorization visible and separate.

**Connection to Nina’s lecture:** [Brand trust and credible claims](../chapters/design-theory/spring-2027/09-brand-trust-and-credible-claims.md). The lecture asks what a trust signal actually proves. In the lab, apply that distinction to an automated pass and a person’s approval. No prior lab is required.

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

## Brand trust exercises

These exercises apply the design lecture. They are separate from the Jung AI walkthrough and do not change the graded assignment.

### Warm-up

**1.** Find a trust signal on a real website: a badge, a seal, a "verified" label, a testimonial count, a security icon. Write down what process it claims to stand for, and whether anything on the page lets you see that process.
*Tests:* reading a trust signal as a claim about a process. *Difficulty:* ★

**2.** Take three statements from a real product's homepage. Classify each as evidence of competence, consistency, or transparency, or as decoration that is evidence of none of them. Justify each classification in one sentence.
*Tests:* the three signals as kinds of evidence. *Difficulty:* ★

**3.** In your own words, explain the difference between *trust* and *trustworthiness* in Mayer, Davis, and Schoorman's model, and the difference between *maximal* and *calibrated* trust in Lee and See's. Give one concrete example of each.
*Tests:* the core definitions the chapter builds on. *Difficulty:* ★

### Application

**4.** Find a real empty state, error message, or search result that could be read as "nothing found" when it might mean "nothing checked." Rewrite it so it states what did not happen and how to proceed.
*Tests:* separating absence of evidence from evidence of absence. *Difficulty:* ★★

**5.** Audit three surfaces of one real product: its homepage, its demo or onboarding, and one failure output you can trigger safely. Trace a single promise across all three in a table like the one in this chapter, and identify the surface where the promise is weakest.
*Tests:* the three-surface comparison; consistency as a trust signal. *Difficulty:* ★★

**6.** A writing tool claims that 90 percent of its summaries are accurate. You check 25 randomly chosen summaries and 19 hold up. Compute the probability of 19 or fewer accurate summaries if the claim were true. State what you conclude and how confident you are. Then explain how the conclusion would change if you had checked 25 of the tool's own showcase examples instead.
*Tests:* binomial reasoning about a claim; random versus chosen samples. *Difficulty:* ★★

**7.** Take one broad claim from your own project. Produce the three-version table from the worked example (broad, narrowed, narrowed with evidence) and specify exactly where on the page the piece of evidence will appear.
*Tests:* narrowing a claim; placing evidence where the reader decides. *Difficulty:* ★★

### Synthesis

**8.** Run the full six-step procedure on a claim in your project, including the second reader. Report what the second reader said they would rely on and what they would still check, then revise. Did you narrow the claim, improve the artifact, or both? Defend the choice.
*Tests:* the complete method and the narrow-versus-improve decision. *Difficulty:* ★★★

**9.** For one product, write two caveats: one you predict will *raise* readers' confidence and one you predict will *lower* it. Use the conditions from the pratfall and stealing-thunder research to explain your predictions, then test both with at least three readers and report the results honestly, including where your predictions failed.
*Tests:* the conditions under which candor builds trust. *Difficulty:* ★★★

### Challenge

**10.** This chapter's most contestable claim is that a brand should aim for calibrated rather than maximal trust. Build the strongest case you can for overclaiming, using the one-encounter market as your starting point. Then propose a design, policy, or business change that would make calibration pay off even in that market. Who would have to make the change, and why haven't they?
*Tests:* the limits of the calibration argument. *Difficulty:* ★★★★

**11.** Find a real design choice that is competent, consistent, and transparent, yet serves the company at the reader's expense. A cancellation flow or a default setting is a good place to look. Argue whether the three-signal model can detect the problem without the fourth question this chapter proposes, and whether that fourth question can be operationalized well enough to audit.
*Tests:* critically examining the trust model itself. *Difficulty:* ★★★★

## Optional sources and verification

- [Original Jung AI artifact](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06b-build-the-recipe/pipeline/run_recipe.py)
- [Recorded evidence and scope of verification](workbench/original-evidence.html?week=09)
- [Instructor verification record](workbench/UPSTREAM.md)
- **What the original work does not establish:** The course review gate is proposed; the original recipe does not enforce a freshly signed approval.
