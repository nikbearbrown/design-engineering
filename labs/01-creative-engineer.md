# Lab 01 · Give a brand editor one useful next action

**In-class worked example · Nik Bear · about 20 minutes.** This is not the student hand-in.

[Optional projection deck for the live lab](../lab-decks/week-01-audience-positioning-and-outcomes-neu.html)

## 1. Executive summary

Turn a Jung AI result into a clear editing handoff. A brand editor should know whether to inspect a passage, revise a sentence, or ask for more information instead of getting stuck at a label.

## 2. Introduction: what already exists

**The project:** Jung AI is a local prototype for reviewing the apparent brand voice of a piece of writing. Madison is the AI toolkit we use to work on that project.

Jung AI’s original local copy test already lists quoted phrases. When the editor has not supplied a target voice, the tool does not compare the draft with one. This lab makes that distinction visible and gives the editor a useful next step.

**Connection to Nina’s lecture:** [Design the handoff](../lectures/week-01-audience-positioning-and-outcomes-neu.html). No prior lab is required.

## 3. Methods: how we’ll do it

**Starting data, supplied here:** A saved analysis of a brewery’s public homepage copy returned Confused, with Rebel 45 and Jester 32 and four exact phrases retained. Rebel means challenging conventions; Jester means playful language. Confused is Jung AI’s category for no clear lead, not a judgment about the writer. No target style was supplied: comparison was not checked, not failed. The brewery’s name and reputation are not needed.

**Tools and access:** Use `Madison plan-a-page` in a supported assistant to draft or critique. Keep a scratch note or whiteboard for the comparison and final decision. [Open the optional browser demo](workbench/studio.html?week=01). No paid API credits, prior files, or clone are required for the in-page walkthrough. An actual Madison run needs an accessible host; if unavailable, work through the supplied example by hand and mark Madison **not run**.

**Work it live:**

1. Make a before card reading ‘Confused · 45 / 32’ and ending with ‘OK.’ Copy the saved result above or write it on the board.
2. Ask Madison for a plain-language label and one next action. Revise the card to give the reader a way to inspect source evidence. For a paper demo, include this explicitly fictional practice line: ‘Break the usual rules.’ Do not present it as a quote from the saved homepage.
3. Compare the cards with the task ‘Find the wording you would review next.’ A peer can point at the paper version; the optional course interface makes the action clickable.

**What to record:** Keep a short row with input or case, where it came from (provided fictional example, saved Jung AI result, or new observation), what actually ran, and your decision. Do not collect personal details.

**Copyable instruction for Madison** (include this lab’s starting data):

```text
Madison, plan a result card for a brand editor. The analysis has no clear lead and the editor supplied no target voice. Do not show a mismatch. Propose a primary action that goes directly to the source wording.
```

## 4. Evaluation: how we’ll tell if it works

- **Pass:** The revised card plainly distinguishes no clear lead from no target comparison. A reviewer can identify a next action without help.
- **Fail or revise:** If the reader assumes the draft failed a target comparison or cannot locate the wording, the handoff fails.
- **Worked outcome to compare against:** Display ‘No clear lead’ and ‘No target voice supplied’, then ‘Review wording in the draft’. The classroom sample is illustrative.

**Next:** [Open the separate student assignment](../assignments/01-creative-engineer.md). Students use the same method on their own project. The output of this demonstration is not their submission.

## Optional sources and verification

- [Original Jung AI artifact](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06a-wrap-your-tool/runs/resp-02-real-brand-no-intent.json)
- [Recorded evidence and scope of verification](workbench/original-evidence.html?week=01)
- [Instructor verification record](workbench/UPSTREAM.md)
- **What the original work does not establish:** This is one saved local result, not a statement about the whole BrewDog brand.
