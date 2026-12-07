# Lab 00 · Orient a writer to a Jung AI result

**In-class worked example · Nik Bear · about 20 minutes.** This is not the student hand-in.

[Optional projection deck for the live lab](../lab-decks/week-00-design-starts-with-a-person-and-a-task-neu.html)

## 1. Executive summary

Write the first sentence a brand editor sees after Jung AI reviews a draft. It should help them tell the difference between a reading of their copy and a judgment about who they are.

## 2. Introduction: what already exists

**The project:** Jung AI is a local prototype for reviewing the apparent brand voice of a piece of writing. Madison is the AI toolkit we use to work on that project.

Jung AI reviews the apparent voice of a piece of brand copy. It compares the writing with twelve recurring brand styles, called archetypes. Here, Sage means language about evidence or method; Rebel means language that challenges rules. The original copy-test screen shows leading styles, scores and quotations. A reader can mistake a score for a probability or a label for a personal diagnosis. This lab adds a plain-language explanation before those details.

**Connection to Nina’s lecture:** [An output is not a verdict](../lectures/week-00-design-starts-with-a-person-and-a-task-neu.html). No prior lab is required.

## 3. Methods: how we’ll do it

**Starting data, supplied here:** Fictional input: “Tear up the playbook, then check the evidence with us. Compare each draft against the same evidence and write down the method so the next editor can repeat the review.” A recorded single run returned Sage 85, Rebel 55, and the label Single. Single means one style leads under the tool’s current rule. These are scores on its own scale, not probabilities.

**Tools and access:** Use `Madison tutorial check-brand-voice` in a supported assistant to draft or critique. Keep a scratch note or whiteboard for the comparison and final decision. No paid API credits, prior files, or clone are required for the in-page walkthrough. An actual Madison run needs an accessible host; if unavailable, work through the supplied example by hand and mark Madison **not run**.

**Work it live:**

1. Save the input and recorded result in a local note. Keep the input unchanged throughout the demonstration.
2. Ask Madison for two one-line explanations. Choose or edit one so it describes this sample and points to words in it.
3. Find the words in the source by eye or with Find. Show the source beside the sentence you would display. If Madison is unavailable, compare the two candidate lines manually.

**What to record:** Keep a short row with input or case, where it came from (provided fictional example, saved Jung AI result, or new observation), what actually ran, and your decision. Do not collect personal details.

**Copyable instruction for Madison** (include this lab’s starting data):

```text
Madison, check brand voice for the fictional copy above. Draft two short introductions for the recorded result. Treat the scores only as tool scores. In each, name the copy, cite a phrase I can locate, and avoid saying what the person is like.
```

## 4. Evaluation: how we’ll tell if it works

- **Pass:** The sentence names the sample and one exact supporting phrase. A reader can say what the result is and that no personal diagnosis was made.
- **Fail or revise:** A sentence that says ‘you are a Sage’, ‘85% confident’, or implies repeated agreement fails.
- **Worked outcome to compare against:** Example: “This draft leans toward an evidence-focused voice; one cue is ‘check the evidence with us.’”

**Next:** [Open the separate student assignment](../assignments/00-start-here.md). Students use the same method on their own project. The output of this demonstration is not their submission.

## Optional sources and verification

- [Original Jung AI artifact](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06a-wrap-your-tool/app/engine.py)
- [Recorded evidence and scope of verification](workbench/original-evidence.html?week=00)
- [Instructor verification record](workbench/UPSTREAM.md)
- **What the original work does not establish:** A single live result is not evidence of steadiness or classification accuracy.
