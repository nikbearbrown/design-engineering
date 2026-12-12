# Lab 04 · Let a writer recover from a draft that is too short

**In-class worked example · Nik Bear · about 20 minutes.** This is not the student hand-in.

[Optional projection deck for the live lab](../lab-decks/week-04-visual-hierarchy-layout-and-interaction-cues-neu.html)

## 1. Executive summary

Design the next step when Jung AI refuses a very short draft. The writer should know that nothing was scored and be able to try again without losing their place.

## 2. Introduction: what already exists

**The project:** Jung AI is a local prototype for reviewing the apparent brand voice of a piece of writing. Madison is the AI toolkit we use to work on that project.

The original copy-test form validates text before scoring it. It requires at least 20 words and caps inputs at 5,000 characters. The lab improves the recovery message and retry path, not the scoring threshold.

**Connection to Nina’s lecture:** [Make failure navigable](../lectures/week-04-visual-hierarchy-layout-and-interaction-cues-neu.html). No prior lab is required.

## 3. Methods: how we’ll do it

**Starting data, supplied here:** Short input: ‘Better brand copy today.’ That is four words. Jung AI’s original local app returned a rejected-input response and zero model calls for a four-word fixture. Try this longer fictional alternative: ‘Compare these two drafts before you publish. Show the evidence that supports your decision and explain how another editor can repeat the review.’

**Tools and access:** Use `Madison critique-a-design` in a supported assistant to draft or critique. Keep a scratch note or whiteboard for the comparison and final decision. [Open the optional browser demo](workbench/studio.html?week=04). No paid API credits, prior files, or clone are required for the in-page walkthrough. An actual Madison run needs an accessible host; if unavailable, work through the supplied example by hand and mark Madison **not run**.

**Work it live:**

1. Use a paper form or open the included retry surface. Enter the four words and show the refusal state before replacing anything.
2. Ask Madison to draft a message that says why no score is available, what is needed, and which action is next. Keep the existing copy visible and return focus to it.
3. Replace the copy with the supplied longer sample. If the offline demo has no prepared quote for that text, record it as eligible but without a prepared result. Do not invent a score. To see a prepared result, use the workbench’s standard sample.

**What to record:** Keep a short row with input or case, where it came from (provided fictional example, saved Jung AI result, or new observation), what actually ran, and your decision. Do not collect personal details.

**Copyable instruction for Madison** (include this lab’s starting data):

```text
Madison, critique this recovery: ‘Try again.’ The copy has four words; the app needs at least 20 and did not score it. Give me one short status, one actionable button label, and no claim about confidence.
```

Optional local replay: `python3 labs/workbench/run.py 04` from the course folder. This is classroom code, not a fresh run of the original scorer.

## 4. Evaluation: how we’ll tell if it works

- **Pass:** With four words, the status says ‘not scored,’ the original text stays visible, and retry is reachable. Longer text clears the length check.
- **Fail or revise:** A score shown for the refused attempt, lost input, or an unexplained ‘Try again’ fails the recovery.
- **Worked outcome to compare against:** “We need at least 20 words to review this draft. Nothing was scored.” Action: “Add more copy.”

**Next:** [Open the separate student assignment](../assignments/04-interaction-design.md). Students use the same method on their own project. The output of this demonstration is not their submission.

## Optional sources and verification

- [Original Jung AI artifact](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06a-wrap-your-tool/runs/resp-01-too-short.json)
- [Recorded evidence and scope of verification](workbench/original-evidence.html?week=04)
- [Instructor verification record](workbench/UPSTREAM.md)
- **What the original work does not establish:** The course retry surface is a teaching adaptation; the original endpoint’s refusal was independently re-run.

## 5. Chapter 5 exercises

[Read the Week 5 design chapter](../chapters/design-theory/spring-2027/05-visual-hierarchy-and-composition.md).

Each exercise names the objective it tests: (1) rank by task and state; (2) express a ranking with the four levers and calculate contrast; (3) group with proximity, alignment and grids; (4) verify and repair reading order; (5) run and record a hierarchy test; (6) critique composition heuristics.

### Warm-up

**W1.** *(Objective 2 · Easy)* Compute the relative luminance of `#111827` and its contrast ratio against white. Show the channel arithmetic. Does it pass WCAG's minimum for normal-size text?

**W2.** *(Objective 1 · Easy)* Pick a screen you use every day — a bank login, a transit app, a course page. Write its three tiers: what you're there to do, what you need first, what can wait. Circle the largest element on the screen and say which tier it belongs to.

**W3.** *(Objective 3 · Easy)* Find a form where the gap between a label and its own field equals the gap between that field and the next label. Sketch the form with corrected spacing, giving the within-group and between-group gaps in pixels.

### Application

**A1.** *(Objective 2 · Medium)* A design system uses `#F59E0B` (amber) text on white for warnings. Calculate the contrast ratio. Then propose a replacement that keeps a warm, warning-like color, reaches at least 4.5:1, and doesn't rely on hue alone to signal a warning. Show your calculation for the replacement.

**A2.** *(Objectives 1, 3 · Medium)* Rank and regroup a checkout page's payment step: order summary, card fields, billing address, promo-code field, Pay button, a "Back to cart" link, security badges and a newsletter opt-in. Name each group, give its tier, and justify one placement that a stakeholder might argue with.

**A3.** *(Objective 4 · Medium)* Take the broken HTML and CSS from the reading-order example. Without changing what the page looks like, rewrite the markup so the source order matches the visual order. Then list the order in which a keyboard user's focus moves through your version.

**A4.** *(Objective 1 · Medium)* Add a sixth state to the state table: the deadline has passed and no file was submitted. Decide what the person is here to do, what becomes Tier 1, and what gets demoted. Write the message text in the voice you developed in Week 04.

### Synthesis

**S1.** *(Objectives 1, 2, 5 · Harder)* Run the full test protocol on the two submission layouts in at least two states (default and failed), with at least four viewers who haven't seen either. Fill in the recording sheet. Identify one case where a viewer's interpretation contradicted your ranking, and make one change in response.

**S2.** *(Objectives 2, 6 · Harder)* Write a short script — in any language — that takes a list of named hex colors and a background color, computes each one's contrast ratio, and prints them ranked from heaviest to lightest. Run it on a palette from a real product you use. Does the ranking it prints match the hierarchy that product's screens seem to intend? Where it doesn't, what's carrying the rank instead?

**S3.** *(Objectives 3, 4 · Harder)* Build the revised submission page on a twelve-column grid in Figma or in code. Document the grid (columns, gutter, margins) and the spacing values, and demonstrate that the same grid places the five states consistently. Then verify that the built page's source order matches the visual order in every state.

### Challenge

**C1.** *(Objective 6 · Open-ended)* The deck calls the rule of thirds and 60–30–10 "starting points, not success criteria," and this chapter reports that balance has weak experimental support as a source of preference. Make the strongest case *for* teaching these heuristics anyway. Then propose a test — small enough for a class to run — that could show whether one of them helps students produce layouts that perform better on the first-notice and next-action tasks. Say what result would make you stop teaching it.

**C2.** *(Objectives 1, 5 · Open-ended)* This chapter treats the person's task as the source of the ranking. But some pages have several people with different tasks — an instructor and a student see the same submission page. Design a ranking method for a screen with two primary users whose tiers conflict, decide whether the answer is one layout, two layouts or a state-driven compromise, and describe how you'd test it.
