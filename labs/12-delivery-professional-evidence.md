# Lab 12 · Give a portfolio reviewer a short proof path

**In-class worked example · Nik Bear · about 20 minutes.** This is not the student hand-in.

[Optional projection deck for the live lab](../lab-decks/week-12-personal-branding-and-an-evidence-led-portfolio-neu.html)

## 1. Executive summary

Write a Jung AI case-study claim a reviewer can check in about a minute. It should show what was actually built, not ask someone to trust a polished screenshot.

## 2. Introduction: what already exists

**The project:** Jung AI is a local prototype for reviewing the apparent brand voice of a piece of writing. Madison is the AI toolkit we use to work on that project.

An earlier Jung AI fact sheet describes a no-UI prototype; later repository files and runs show a local copy-test screen. The final packet lists hosted access, a public tool link, and other items as unfinished. Those are different states, and the case study should identify which one the evidence supports.

**Connection to Nina’s lecture:** [Make a portfolio claim easy to check](../lectures/week-12-personal-branding-and-an-evidence-led-portfolio-neu.html). No prior lab is required.

## 3. Methods: how we’ll do it

**Starting data, supplied here:** Use these two verified observations: the original local form loaded and its short-copy endpoint rejected a four-word draft before any model calls. A recorded live one-reading smoke also completed. There is no evidence here of public deployment or calibrated classification accuracy.

**Tools and access:** Use `Madison check-claims` in a supported assistant to draft or critique. Keep a scratch note or whiteboard for the comparison and final decision. No paid API credits, prior files, or clone are required for the in-page walkthrough. An actual Madison run needs an accessible host; if unavailable, work through the supplied example by hand and mark Madison **not run**.

**Work it live:**

1. Write two linked claim–proof–limit rows using the observations above. Add a short source label: local browser/HTTP re-run, recorded model reading, or original design file.
2. Ask Madison to flag any verb that overstates the work, such as ‘launched’ or ‘validated’. Rewrite it using the evidence available. Attribute the original team’s design, your classroom change, and any AI assistance separately.
3. Give a cold reviewer one claim and ask them to locate its proof. If nobody is available, time your own walkthrough and label it as such.

**What to record:** Keep a short row with input or case, where it came from (provided fictional example, saved Jung AI result, or new observation), what actually ran, and your decision. Do not collect personal details.

**Copyable instruction for Madison** (include this lab’s starting data):

```text
Madison, check these two portfolio claims against the three facts provided. Mark which words are supported and replace overclaims with narrower language. Tell me which link or check should sit next to each claim.
```

## 4. Evaluation: how we’ll tell if it works

- **Pass:** Each claim has one directly relevant proof or reproducible check and one scope limit. A reader can find which work was yours.
- **Fail or revise:** ‘Publicly deployed’, ‘accurately classifies brands’, or a claim with no inspectable proof fails.
- **Worked outcome to compare against:** Example: ‘The local copy test rejects undersized copy before scoring.’ Proof: local HTTP replay, four words, zero calls. Limit: local test only.

**Next:** [Open the separate student assignment](../assignments/12-delivery-professional-evidence.md). Students use the same method on their own project. The output of this demonstration is not their submission.

## Optional sources and verification

- [Original Jung AI artifact](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/final-portfolio-presentation/README.md)
- [Recorded evidence and scope of verification](workbench/original-evidence.html?week=12)
- [Instructor verification record](workbench/UPSTREAM.md)
- **What the original work does not establish:** The case study must not turn older or newer docs into proof that a public tool was deployed.
