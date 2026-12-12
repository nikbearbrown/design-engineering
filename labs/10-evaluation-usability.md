# Lab 10 · Write a quote test that can disagree

**In-class worked example · Nik Bear · about 20 minutes.** This is not the student hand-in.

[Optional projection deck for the live lab](../lab-decks/week-10-accessible-design-and-human-usability-checks-neu.html)

## 1. Executive summary

Show that a quote check can catch made-up evidence in a Jung AI result. Then show what that test cannot tell us about the meaning of an accurate quote.

## 2. Introduction: what already exists

**The project:** Jung AI is a local prototype for reviewing the apparent brand voice of a piece of writing. Madison is the AI toolkit we use to work on that project.

The original pipeline independently checks the actual submitted text for cited phrases. Its built-in stand-in tests include an invented quote and stop before scoring; all 12 cases passed in the audit. Exact wording is a job a script can do. Whether those words support a style interpretation is a separate judgment.

**Connection to Nina’s lecture:** [A test has to be able to disagree](../lectures/week-10-accessible-design-and-human-usability-checks-neu.html). No prior lab is required.

## 3. Methods: how we’ll do it

**Starting data, supplied here:** Fictional text: ‘Before publishing, compare each draft against the same evidence and ask the next editor to repeat the review.’ Test A: ‘compare each draft against the same evidence’, present and relevant to an evidence-focused reading. Test B: ‘conquer every obstacle’, absent. Test C: ‘repeat the review’, present, but does not by itself support a heroic-style claim.

**Tools and access:** Use `Madison check-claims` in a supported assistant to draft or critique. Keep a scratch note or whiteboard for the comparison and final decision. No paid API credits, prior files, or clone are required for the in-page walkthrough. An actual Madison run needs an accessible host; if unavailable, work through the supplied example by hand and mark Madison **not run**.

**Work it live:**

1. Write expectations before running anything: A present, B absent, C present but relevance not established. First apply the weak rule ‘not empty’ and note that B wrongly passes.
2. Use Find or the supplied classroom exact-check runner to check all three. Ask Madison for a separate reviewer question, not a new fact about the quote.
3. Give a human the claimed heroic reading for C. Ask them to explain the connection using the quoted text. Record whether they can justify it; do not count an AI answer as human observation.

**What to record:** Keep a short row with input or case, where it came from (provided fictional example, saved Jung AI result, or new observation), what actually ran, and your decision. Do not collect personal details. If a peer is available, write down their first response and whether you gave them a hint. Otherwise mark the human check **not run** or explicitly label a solo walkthrough.

**Copyable instruction for Madison** (include this lab’s starting data):

```text
Madison, write a test card distinguishing literal presence from whether a phrase supports the proposed style. Include these three cases and one neutral question a person can answer. Don’t revise the expected results after seeing the outputs.
```

Optional local replay: `python3 labs/workbench/run.py 10` from the course folder. This is classroom code, not a fresh run of the original scorer. For the deliberately weak control, run `python3 labs/workbench/run.py --check weak` and expect one failed test; `--check scoped` should pass all three tests.

## 4. Evaluation: how we’ll tell if it works

- **Pass:** Weak rule incorrectly accepts B; exact matching passes A and C but blocks B. C is still pending human relevance review unless a real person checks it.
- **Fail or revise:** If the test cannot reject B, or a literal match is reported as proof of the style label, the test fails.
- **Worked outcome to compare against:** Contrast for the lecture: one deterministic no, one deterministic yes, and a separate, reasoned human decision.

**Next:** [Open the separate student assignment](../assignments/10-evaluation-usability.md). Students use the same method on their own project. The output of this demonstration is not their submission.

## 5. Week 7 design chapter exercises

These exercises go with the [design chapter](../chapters/design-theory/spring-2027/07-accessibility-personal-brand.md). Each exercise names the objective it tests. Objectives: (1) map a barrier to a WCAG principle and success criterion; (2) calculate contrast and choose a shade that passes for its role; (3) test resizing and reflow and repair the layout; (4) check a résumé, a tool and a portfolio by hand and explain what a scan can't show; (5) record a failure and a repair, and state the result without overclaiming.

### Warm-up

**W1.** *(Objective 2 · Easy)* Compute the contrast ratio of `#595959` on white. Show the channel arithmetic. Does it pass for ordinary text? For large text?

**W2.** *(Objective 1 · Easy)* For each barrier, name the WCAG principle and the success criterion number: (a) a video with no captions; (b) a modal dialog that keyboard focus can enter but not leave; (c) a form field whose only label is placeholder text that disappears on typing; (d) a custom toggle that a screen reader announces only as "clickable."

**W3.** *(Objective 4 · Easy)* Open your own résumé PDF. Try to select and copy a paragraph, then list every link in it as a screen reader would read it aloud. Rewrite any link whose text wouldn't tell a listener where it goes.

### Application

**A1.** *(Objective 2 · Medium)* Take the primary brand color you chose in Week 06. Compute its contrast on your actual background colors, and fill in a role grid — body text, large text, control borders and focus indicator — marking each pass or fail. Where it fails, find the nearest shade that passes, and show its ratio.

**A2.** *(Objective 3 · Medium)* Set your browser window to 1,280 pixels wide and zoom one portfolio page to 400 percent. Record every place where ordinary text requires sideways scrolling, a label clips, or a panel covers an action. Fix one, and show the before and after.

**A3.** *(Objective 4 · Medium)* Complete the main task of your own tool or demo using only Tab, Shift+Tab, Enter and Space. Draw the tab order as numbered circles on a screenshot. Mark each point where focus disappears, lands somewhere unexpected, or is hidden behind another element.

**A4.** *(Objective 4 · Medium)* Run one automated accessibility checker on a portfolio page, then check the same page by hand for headings, alternative text quality, focus visibility and error recovery. List what the scanner caught, what only your hand check caught, and one thing neither could tell you.

### Synthesis

**S1.** *(Objectives 4, 5 · Harder)* Run the lecture's practice with a peer on a real artifact: give one goal without explaining the interface, observe the first barrier, and complete the five-field record. Repair the barrier and retest the same task with a different peer. Submit the record with both results.

**S2.** *(Objectives 1, 2, 5 · Harder)* Write the accessibility line for your portfolio's case-study page in two versions: an overclaim ("fully accessible") and an accurate statement of what you checked, what you fixed and when. Then list the additional checks you would need before the stronger claim could be true.

**S3.** *(Objectives 3, 4 · Harder)* Make one artifact that isn't a web page accessible to the same standard of judgment: a slide from a talk or a 60-second demo video. For the slide, check type size for the viewing distance and contrast. For the video, add captions and check that every on-screen action is also spoken or described. Report the first result and the retest for each check.

### Challenge

**C1.** *(Objective 1 · Open-ended)* The chapter puts disabled people first and the persona spectrum's temporary and situational examples second, citing Blake Reid's warning about "accessibility without disability." Argue for or against that ordering in a design review for a real product. What could go wrong if a team justified accessibility work only by its benefits to everyone? What evidence would change your position?

**C2.** *(Objectives 4, 5 · Open-ended)* Automated scanners check measurable properties; the linked [human decision lab](07-agentic-systems.md) workflow checks a literal quote before a person judges its meaning. Design a two-stage accessibility review for your own project on the same pattern: what the script checks, what a named person must judge, and what record each stage leaves. Identify one barrier that would pass both stages and still exclude someone, and say how you would catch it.

## Optional sources and verification

- [Original Jung AI artifact](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/04-scale-and-intelligence/tests/run_error_tests.py)
- [Recorded evidence and scope of verification](workbench/original-evidence.html?week=10)
- [Instructor verification record](workbench/UPSTREAM.md)
- **What the original work does not establish:** The upstream stand-in suite tests behavior around the model. It does not validate the semantic accuracy of the model.
