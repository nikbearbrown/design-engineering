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

## 5. Chapter 12 exercises

These exercises go with the [design chapter](../chapters/design-theory/spring-2027/12-personal-branding-and-the-portfolio-story.md). Each exercise names the objective it tests. Objectives: (1) write a personal promise and use it to select evidence; (2) structure a case around a decision and its strongest alternative; (3) attribute work across yourself, teammates, borrowed assets and tools; (4) tell an unsuccessful trial so it shows judgment; (5) run the read-aloud test and revise; (6) design a share that gives its audience something usable.

### Warm-up

**W1.** *(Objective 1 · Easy)* Write two candidate promises for yourself. For each, list the three moves it predicts your evidence should show. If you can't name what a promise predicts, rewrite it until you can.

**W2.** *(Objective 5 · Easy)* Rewrite each phrase as a specific action or work sample from your own record: "strong collaborator," "passionate about accessibility," "detail-oriented," "fast learner." If you have no action to put in its place, delete the phrase.

**W3.** *(Objective 3 · Easy)* Write a one-paragraph "who did what" line for one team project: your role, each teammate's role, any tool's role with what you verified, and the clearance status of every borrowed asset in the case.

### Application

**A1.** *(Objective 1 · Medium)* Run your stronger promise from W1 across every entry in your Week 01 evidence record, using the chapter's three-column filter. Choose your headline cases and explain in two sentences what the filter told you about the promise.

**A2.** *(Objective 2 · Medium)* For one case, write the strongest plausible alternative to the approach you chose. Explain why a reasonable person might have chosen it and what tipped your decision. Then show it to a classmate and ask whether they find the alternative genuinely plausible; revise if they don't.

**A3.** *(Objective 4 · Medium)* Write a 150-word account of an unsuccessful trial from your own work: what you tried, how you noticed it wasn't working, what you changed and what you took from it. Then rewrite the same account as an unsupported success claim, and explain in two sentences which version shows more of your judgment.

**A4.** *(Objective 2 · Medium)* Rewrite one existing project description — yours, or a public portfolio case — in STAR format and in the chapter's five-part sequence. Compare the two: which claims grew, which disappeared, and which became checkable?

### Synthesis

**S1.** *(Objectives 2, 3, 4 · Harder)* Write one complete portfolio case for your strongest entry: the five parts, the unsuccessful trial placed inside the case, a proof path beside each key claim and a full attribution line. Keep it under 500 words.

**S2.** *(Objectives 5, 2 · Harder)* Run the read-aloud test on your S1 case with two listeners who don't know the project. Record each answer to the three questions, diagnose which part of the case each weak answer points to, revise, and test the revision with a third listener.

**S3.** *(Objectives 6, 1 · Harder)* Design one share for the case — a ten-minute talk outline, a 600-word article draft, or a public demo script — for a specific audience you name. State what the audience can do afterward that they couldn't do before, and how the share supports your promise without claiming it.

### Challenge

**C1.** *(Objective 4 · Open-ended)* The chapter argues that an unsuccessful trial helps when the case also shows competence, and cites the pratfall effect with a caution. Design a small study that could test whether early-career portfolios that include a failed trial are rated differently from those that don't, at the same level of shown competence. What would you hold constant, what would you measure, and what result would change the chapter's advice?

**C2.** *(Objectives 1, 6 · Open-ended)* Haushofer's CV of Failures received more attention than his research. Write a short argument about when attention to a share helps the work it points to and when it substitutes for it. Propose one measure, other than clicks or reactions, that you could use to tell the difference for your own shares.

## Optional sources and verification

- [Original Jung AI artifact](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/final-portfolio-presentation/README.md)
- [Recorded evidence and scope of verification](workbench/original-evidence.html?week=12)
- [Instructor verification record](workbench/UPSTREAM.md)
- **What the original work does not establish:** The case study must not turn older or newer docs into proof that a public tool was deployed.
