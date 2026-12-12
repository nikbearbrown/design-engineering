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

## 5. Chapter 13 exercises

[Read the Week 13 design chapter](../chapters/design-theory/spring-2027/13-final-design-critique-group-one.md).

### Warm-up

**1.** Write two opening statements for your final project: one that names the artifact and one that names a person and their goal. Make sure the second says nothing about where controls are or what they do.
*Tests:* audience-and-task framing without explaining in advance. *Difficulty:* ★

**2.** Using the Nielsen–Landauer formula, compute the share of problems three viewers would find if $L = 0.31$ and if $L = 0.15$. In two sentences, explain what the difference means for how you should interpret a three-person review.
*Tests:* the problem-discovery model and its sensitivity to $L$. *Difficulty:* ★

**3.** Rewrite each of these pieces of advice as an observation a designer could act on: "make the button bigger," "too cluttered," "the colors don't work." You may invent a plausible observation for each, but label it as invented.
*Tests:* observation before advice. *Difficulty:* ★

### Application

**4.** Run a first-action test on your project with three people outside the class. Use only your opening statement, no explanations. Record each first action in a table like the worked example's, and write the hypothesis suggested by the pattern of misses.
*Tests:* the full first-action protocol. *Difficulty:* ★★

**5.** Choose a second direction from your earlier work. Write a short comparison stating what it does better, what it costs, and the specific piece of evidence that tipped your choice. Confirm in one sentence that the goal and available information were held constant; if they weren't, say what you would change to make the comparison fair.
*Tests:* controlled comparison; evidence versus preference. *Difficulty:* ★★

**6.** Trigger one failure state in your project. Evaluate it against WCAG 3.3.1 and 3.3.3: is the error identified and described in text, and is a correction suggested where one is known? Then describe whether a person following the message returns to their task.
*Tests:* recovery as more than visibility. *Difficulty:* ★★

### Synthesis

**7.** Take one critique note you received (or gave) this week. Turn it into the three-part record: observed behavior, two possible reasons, and a check that distinguishes the repairs. Run the check if you can and report which reason it supported.
*Tests:* strong inference applied to design critique. *Difficulty:* ★★★

**8.** Write your priority-revision record before revising: the observation, the hypothesis, the repair, and the check you'll run in Week 14. Explain why you chose this revision over at least two others you considered.
*Tests:* choosing one interpretable change; documenting why. *Difficulty:* ★★★

### Challenge

**9.** This chapter's most contestable claim is that a designer should show the artifact *without* explaining it first. Identify a kind of design for which explaining first would produce a better review, and argue for it. Then design a review protocol for that kind of design that still protects against the curse of knowledge.
*Tests:* the limits of the first-action protocol. *Difficulty:* ★★★★

**10.** Classmates are a biased sample of viewers. Predict, for your own project, one problem peers are likely to miss that newcomers would hit, and one problem peers might flag that newcomers wouldn't notice. Design a small comparison that would test your predictions.
*Tests:* reasoning about who the evidence comes from. *Difficulty:* ★★★★
