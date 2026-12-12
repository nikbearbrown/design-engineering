# Lab 08 · Defend a working Jung AI slice without overclaiming

**In-class worked example · Nik Bear · about 20 minutes.** This is not the student hand-in.

[Optional projection deck for the live lab](../lab-decks/week-08-art-direction-comparison-and-midterm-critique-neu.html)

## 1. Executive summary

Practice a short midterm defense with one result the tool can demonstrate and one limitation you can explain. A reviewer should know what works now and what is still unproven.

## 2. Introduction: what already exists

**The project:** Jung AI is a local prototype for reviewing the apparent brand voice of a piece of writing. Madison is the AI toolkit we use to work on that project.

The original project has a local copy-test prototype and saved runs. It reports which style led and whether repeated readings agreed, but the score values can still move. Its earlier evaluation found that only four of twelve texts kept both top style and category across three readings. This lab makes that limit part of the story.

**Connection to Nina’s lecture:** [The Same 10 Images: Midterm Design Critique](../chapters/design-theory/spring-2027/08-the-same-10-images.md). No prior lab is required. In the lecture, you test what a design communicates. In the Jung AI lab, apply that same check to whether a reviewer can repeat the tool’s claim and its limit.

## 3. Methods: how we’ll do it

**Starting data, supplied here:** Saved illustrative case: evidence-oriented Sage led on all three runs with scores 88, 90 and 88, and the category stayed Single. The second style, Caregiver, still moved by 24 points. Contrast: the furniture-site example stayed Creator first but changed category from Confused to Single to Mixed. Both are saved results, not live classroom tests.

**Tools and access:** Use `Madison defend-a-design` in a supported assistant to draft or critique. Keep a scratch note or whiteboard for the comparison and final decision. No paid API credits, prior files, or clone are required for the in-page walkthrough. An actual Madison run needs an accessible host; if unavailable, work through the supplied example by hand and mark Madison **not run**.

**Work it live:**

1. Draft a short demonstration: audience and task, steady example, unstable example, evidence and one design decision.
2. Use Madison to generate two skeptical reviewer questions. Close it before answering. Point to the numbers supplied above and defend reporting all readings instead of only a synthesized label.
3. Ask someone to repeat back one claim and one limit. If rehearsing alone, write that recap yourself and label it a rehearsal.

**What to record:** Keep a short row with input or case, where it came from (provided fictional example, saved Jung AI result, or new observation), what actually ran, and your decision. Do not collect personal details. If a peer is available, write down their first response and whether you gave them a hint. Otherwise mark the human check **not run** or explicitly label a solo walkthrough.

**Copyable instruction for Madison** (include this lab’s starting data):

```text
Madison, play the reviewer for this demo. Ask why repeated output does not prove accuracy, and what evidence supports the decision to show variation. Do not write the presenter’s answers.
```

## 4. Evaluation: how we’ll tell if it works

- **Pass:** You can distinguish steady top style from steady score and distinguish repeatability from accuracy without consulting AI.
- **Fail or revise:** If you promise verified accuracy or broad reliability from these two examples, the defense fails.
- **Worked outcome to compare against:** “One example names the same lead each time but the scores still vary. Another changes category. That is why the result shows the readings.”

**Next:** [Open the separate student assignment](../assignments/08-midterm-defense.md). Students use the same method on their own project. The output of this demonstration is not their submission.

## Design critique exercises

These exercises apply Nina’s design lecture. Keep results separate from the in-class Jung AI rehearsal above; the graded submission is still governed by the assignment.

Each exercise names the objective it tests: (1) explain and calculate convergence; (2) run the covered-logo test and diagnose; (3) separate familiar controls from distinctive messages; (4) set up matched viewing conditions; (5) facilitate a critique and revise; (6) retest against an accessibility check.

### Warm-up

**W1.** *(Objective 1 · Easy)* Search a stock library for "team collaboration" and "student studying." Screenshot the first screen of each. Describe the three most repeated visual ideas — the subject, the crop, the point of view — without naming any specific photo.

**W2.** *(Objective 4 · Easy)* What x-height does a line of text need to reach 0.2° at 5 meters? At 30 cm? Show the calculation for each.

**W3.** *(Objective 3 · Easy)* On a website you use often, list three elements that should stay conventional and one that should be distinctive. Give a one-line reason for each.

### Application

**A1.** *(Objective 1 · Medium)* Rerun the worked example's model with $s = 0.8$ and $s = 1.5$. Report the top-ten share and the expected number of colliding pairs among 30 designers for each. In a sentence, say what behavior each value of $s$ represents.

**A2.** *(Objective 2 · Medium)* Find two real organizations in the same category — two universities, two banks, two coffee chains. Take one comparable piece from each (a homepage hero, an ad, a social post), cover the names and fill in the audit grid. Where does each one's distinctiveness live?

**A3.** *(Objective 5 · Medium)* Rewrite these responses as neutral questions in the Critical Response Process sense: "The photo is too dark." "Nobody will understand the headline." "This looks like every other poster."

**A4.** *(Objective 6 · Medium)* White text sits over a photo whose lightest area behind the letters is `#C8C8C8`. Calculate the contrast ratio. Then find the smallest black-scrim opacity, to the nearest 10%, that brings it to 4.5:1. Assume the blended color is a weighted average of the encoded channel values.

### Synthesis

**S1.** *(Objectives 2, 5 · Harder)* Run the full midterm protocol on your own piece: decision sentence, matched boards, covered-logo audit, a Critical Response Process session with at least three responders, one revision, and a retest with new responders. Submit the completed critique record.

**S2.** *(Objectives 1, 2 · Harder)* Generate eight images from the same underspecified prompt for your project ("a poster for a student design demo"). Run the covered-logo audit across them, as if they came from eight different organizations. Then write a prompt that encodes your decision sentence. Generate eight more and audit again. Report what changed, and which decision dimension the prompt could not fix.

**S3.** *(Objectives 4, 6 · Harder)* Your midterm piece will appear in at least two contexts. Compute the viewing angle of its smallest essential text in each, report the contrast of its weakest text-over-background pair, and fix whichever fails. Show the first result and the retest for both checks.

### Challenge

**C1.** *(Objectives 1, 3 · Open-ended)* This chapter argues that sameness comes from a missing decision, not from the tools. Attack that claim. Jakob's Law says familiarity has real value, and the fashion houses had a real legibility problem to solve. Under what conditions is converging on what everyone else does the *right* decision for the message itself, not just for the controls? Propose a test that would tell you, for a specific piece, whether a familiar message is serving the audience or failing the brand.

**C2.** *(Objectives 1, 5 · Open-ended)* The Hintze study removed people from the loop and watched images converge. Design a loop with a person in it — a generator, a critic and a human with a decision sentence — and specify what the human must do at each round to keep the output from drifting toward the twelve motifs. What would you measure to know whether your loop works?

## Optional sources and verification

- [Original Jung AI artifact](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/midterm-pitch-deck/README.md)
- [Recorded evidence and scope of verification](workbench/original-evidence.html?week=08)
- [Instructor verification record](workbench/UPSTREAM.md)
- **What the original work does not establish:** The reported 15/37 agreement is with one strategist’s brand-level labels, not accuracy or calibrated confidence.
