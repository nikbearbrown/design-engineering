# Lab 01 · Give a brand editor one useful next action

**In-class worked example · Nik Bear · about 20 minutes.** This is not the student hand-in.

[Optional projection deck for the live lab](../lab-decks/week-01-audience-positioning-and-outcomes-neu.html)

## 1. Executive summary

Turn a Jung AI result into a clear editing handoff. A brand editor should know whether to inspect a passage, revise a sentence, or ask for more information instead of getting stuck at a label.

## 2. Introduction: what already exists

**The project:** Jung AI is a local prototype for reviewing the apparent brand voice of a piece of writing. Madison is the AI toolkit we use to work on that project.

Jung AI’s original local copy test already lists quoted phrases. When the editor has not supplied a target voice, the tool does not compare the draft with one. This lab makes that distinction visible and gives the editor a useful next step.

**Connection to Nina’s lecture:** [Audience, positioning, and personal branding](../chapters/design-theory/spring-2027/01-audience-positioning-and-personal-branding.md). No prior lab is required.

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

## 5. Chapter 1 exercises: audience, positioning, and personal branding

These exercises apply the [textbook chapter](../chapters/design-theory/spring-2027/01-audience-positioning-and-personal-branding.md). They belong in the lab, not in the design lecture. Start with the saved Jung AI case above or your own project if the instructor asks. The initial example and exercise bank are separate from the graded assignment.

### In-class bridge: make one defensible claim

1. **Design first, by hand.** The audience is a brand editor deciding what wording to review next. Name the current alternative, such as rereading the draft and marking passages by hand. Write one proposed outcome that the saved run can support. Write down its limit: no target voice was supplied, so no target comparison was run.
2. **Use Madison as a draft partner.** Give it the saved result and your design constraints. Ask for two result-card headlines supporting the same action, one evidence link/action, and a sentence explaining the limitation. Do not ask it to invent a quote or a result. If you cannot run Madison, draft the alternatives by hand and write “not run.”
3. **Test without coaching.** Show one card to a peer. Ask: “What can you do next? What did the tool not check?” Record the answer without correcting the person mid-task. If they infer that the copy failed a target match, revise and retest. Record the input or artifact, your original line, the revision, and the evidence that supported your decision.

Use Exercises 1, 3, and 6 as the closest follow-on practice; the remaining exercises are available for a longer lab or follow-up. A quick record can use these columns:

| Person and decision | Current alternative | Bounded outcome | Evidence and limit | Peer retelling | Revision |
| --- | --- | --- | --- | --- | --- |
| [one reader] | [what they do now] | [one claim] | [linked artifact; what was not checked] | [verbatim if permission allows] | [what changed] |

### Evidence-record template

- What I built, including which part was mine:
- Who benefited and what evidence shows it:
- Where a reader can inspect it:
- What it does not do:
- One sentence somebody could use to recommend my work:

### Exercises: Warm-up

**1. Feature to outcome.** *(Easy)* Rewrite each feature statement as an outcome for a named person you invent and describe in one line: (a) "A Figma plugin that exports design tokens to JSON." (b) "A vector database with hybrid search." (c) "A CI pipeline that runs accessibility checks on every pull request." For each outcome, write one sentence on what you'd have to demonstrate for it to be true.
*Tests: telling a feature from an outcome, and checking the outcome against capability.*

**2. Find the real alternative.** *(Easy)* For each tool in Exercise 1, name the person's current alternative as a step-by-step routine, not a competing product. Mark the step that costs the most labor for the least judgment.
*Tests: the audience machinery, especially the alternative.*

**3. Which test fails?** *(Easy)* For each claim, name the test it fails first and say why in one sentence. (a) "Revolutionizing how teams collaborate." (b) "Cuts report generation from two hours to ten minutes," when the measurement was on a single report. (c) "Built with React, TypeScript, and a custom state machine." (d) "Only twelve beta seats left!" (e) "Our assistant answers questions about your codebase."
*Tests: the five tests as diagnostic tools.*

### Exercises: Application

**4. Fill in Moore's blanks, then remove one.** *(Medium)* Write a Moore-style positioning statement for a project of your own. Then delete the "Unlike" clause and reread the sentence. Does the key benefit still say anything? If it does, explain what it's implicitly comparing against. If it doesn't, explain what that tells you about your claim.
*Tests: why the field built the alternative into the grammar.*

**5. Two audiences, one headline.** *(Medium)* Name two legitimate audiences for one of your projects. Write a headline for each. Choose one to get the headline and justify the choice in three sentences. Then describe the demonstration that goes with that headline, and explain why the other audience's demo would fail the trust test under this headline.
*Tests: choosing which audience gets the headline, and matching the demonstration to the promised outcome.*

**6. The retelling protocol.** *(Medium)* Give a classmate your headline and two supporting sentences. Talk about something else for ten minutes, then ask what your project does. Write down their answer word for word. Compare it with your headline and name any outcome they remembered that you can't support. Revise and run it again with a different classmate.
*Tests: the elevator test run honestly, and revising when a peer remembers an outcome you can't support.*

**7. Place it on the matrix.** *(Medium)* Plot your project on Kawasaki's value × uniqueness matrix three times, once against each of three different alternatives your audience might use. If it lands outside the target corner against the alternative your audience actually uses, either change the audience or change the claim, and say which you chose and why.
*Tests: scarcity as relative to an alternative and an audience.*

### Exercises: Synthesis

**8. Write one evidence-record entry.** *(Medium–Hard)* Using the template from the chapter, write one entry for something you built. Adjectives describing yourself are banned. Include a "what it doesn't do" line and a recommendable sentence. Give only the entry to a classmate and ask them to write one sentence recommending you. Report their sentence and say which field you'll fix if it doesn't match yours in substance.
*Tests: personal brand as positioning applied to yourself, and all five tests as fields of the record.*

**9. Link every claim to a run.** *(Hard)* Take a project page or README you've written (for any project, in any course). For each claim of fact about what the system does, link the specific artifact that supports it: a logged run, a test, a recorded demo, a measurement. Cut or rewrite every claim you can't link. Report how many claims survived unchanged, how many you rewrote, and how many you cut.
*Tests: the trust test, and the connection between agent logs and believable claims.*

### Exercises: Challenge

**10. Argue against the chapter.** *(Hard)* The chapter's most contestable claim is that the brand follows the work. Build the strongest case you can that visibility should come *before* the work: that an audience creates the opportunities in which good work gets done. Use at least one documented career or company as evidence, and cite it. Then name the specific evidence that would settle the disagreement, and say how you'd collect it.
*Tests: whether you can evaluate the chapter's design philosophy rather than just apply it.*

**11. When there's no alternative.** *(Hard)* The alternative-first method assumes the person already does *something*. Find a real product category that, when it launched, had no clear alternative for its first users. Explain how positioning worked, or failed, without an "unlike" clause. Dunford notes that creating a new category means you also have to create the demand for it. Does that make the alternative-first method wrong, or just harder? Defend your answer.
*Tests: the limits of the positioning machinery, and where the next weeks' material has to pick up.*

## Optional sources and verification

- [Original Jung AI artifact](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06a-wrap-your-tool/runs/resp-02-real-brand-no-intent.json)
- [Recorded evidence and scope of verification](workbench/original-evidence.html?week=01)
- [Instructor verification record](workbench/UPSTREAM.md)
- **What the original work does not establish:** This is one saved local result, not a statement about the whole BrewDog brand.
