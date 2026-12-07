# Lab 05 · Make first and second place readable without color

**In-class worked example · Nik Bear · about 20 minutes.** This is not the student hand-in.

[Optional projection deck for the live lab](../lab-decks/week-05-color-typography-and-a-reusable-identity-neu.html)

## 1. Executive summary

Make it easy to tell which two brand styles lead in a Jung AI result, even in grayscale. The user should not have to guess which color means first place.

## 2. Introduction: what already exists

**The project:** Jung AI is a local prototype for reviewing the apparent brand voice of a piece of writing. Madison is the AI toolkit we use to work on that project.

In the project palette, Deep Red and Ink Blue are visually distinct by hue, but their reported contrast against each other is only 1.05:1. The proposed Twelve Cells design adds explicit role labels and distinct marks. This lab turns that idea into a reusable rule that travels from the result to the review list.

**Connection to Nina’s lecture:** [Repeat meaning, not only color](../lectures/week-05-color-typography-and-a-reusable-identity-neu.html). No prior lab is required.

## 3. Methods: how we’ll do it

**Starting data, supplied here:** Example result: first, Sage (an evidence-oriented voice); second, Rebel (a voice that challenges conventions). Original pair: Deep Red #8C1D18 and Ink Blue #1F4E79. Example role marks: solid 1ST and patterned 2ND. They are part of a classroom design proposal.

**Tools and access:** Use `Madison build-a-brand-guide` in a supported assistant to draft or critique. Keep a scratch note or whiteboard for the comparison and final decision. [Open the optional browser demo](workbench/original-evidence.html?week=05). No paid API credits, prior files, or clone are required for the in-page walkthrough. An actual Madison run needs an accessible host; if unavailable, work through the supplied example by hand and mark Madison **not run**.

**Work it live:**

1. Draw a result card and a review-list row. Put a two-color-only version on each, then make a shared labeled version. You can do this on paper, or in Figma. The optional evidence panel shows the two marks in monochrome.
2. Ask Madison to express one rule: the visible role name and distinct mark carry meaning; color is supplemental. Apply it in both places.
3. Cover or remove color, then ask a reader to identify first and second. Change the shared wording once and inspect both instances.

**What to record:** Keep a short row with input or case, where it came from (provided fictional example, saved Jung AI result, or new observation), what actually ran, and your decision. Do not collect personal details. If a peer is available, write down their first response and whether you gave them a hint. Otherwise mark the human check **not run** or explicitly label a solo walkthrough.

**Copyable instruction for Madison** (include this lab’s starting data):

```text
Madison, build a tiny design-system rule for first and second in a brand-copy result. Require visible 1ST/2ND labels and different marks, not hue alone. Show how the same rule applies to a result card and review row.
```

## 4. Evaluation: how we’ll tell if it works

- **Pass:** In both views a reviewer can identify rank with color removed; a shared token update leaves matching text in both views.
- **Fail or revise:** If removing color erases the distinction, or the component has contradictory labels across views, the check fails.
- **Worked outcome to compare against:** Example shared rule: 1ST + filled mark; 2ND + dashed mark. This check does not replace a full accessibility audit.

**Next:** [Open the separate student assignment](../assignments/05-design-systems.md). Students use the same method on their own project. The output of this demonstration is not their submission.

## Optional sources and verification

- [Original Jung AI artifact](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/08-visual-identity-and-wireframes/style-guide/contrast-report.md)
- [Recorded evidence and scope of verification](workbench/original-evidence.html?week=05)
- [Instructor verification record](workbench/UPSTREAM.md)
- **What the original work does not establish:** The pair ratio and monochrome check are specific evidence, not a claim of comprehensive accessibility compliance.
