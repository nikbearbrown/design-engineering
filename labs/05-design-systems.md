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

## 5. Chapter 6 exercises

[Read the Week 6 design chapter](../chapters/design-theory/spring-2027/06-color-typography-and-logos.md).

### Warm-up

**1.** Compute the relative luminance of `#2563EB` and its contrast ratio against white. Show all three steps. Then state which text roles it could serve on a white surface, and whether white text on a `#2563EB` button needs to be large.
*Tests:* the luminance and contrast machinery; contrast as symmetric. *Difficulty:* ★

**2.** Explain to someone who hasn't read this chapter why red text on a green background is hard to read even though red and green are complements. Your explanation must use the words *hue* and *luminance* and must not use the word *contrast* until its last sentence.
*Tests:* the distinction between the property the wheel arranges and the property reading depends on. *Difficulty:* ★

**3.** Pick one real web page. Identify which colors on it serve the surface, text, accent, and state roles. Name one place where a single color appears to serve two roles, and say what confusion that could cause.
*Tests:* reading a palette as roles. *Difficulty:* ★

### Application

**4.** The studio wants an accent that can serve as link text on both its white surface and its dark `#111827` surface. Propose either one value that passes 4.5 to 1 on both, or a pair of values (one per surface), and show the contrast calculations. If you found a single value, explain what it costs in color character compared with the original orange.
*Tests:* roles versus values; computing contrast on two surfaces. *Difficulty:* ★★

**5.** Choose two type families you're considering for a project. Set the same title, body paragraph, label, and note in each, at the sizes they'll actually appear. Write a short comparison naming at least two specific features (x-height, aperture, spacing, letter distinctness) that decided the result, and one way the result differed from what the families' categories would have predicted.
*Tests:* testing type at size rather than by category. *Difficulty:* ★★

**6.** Take a real logo (yours or a brand you choose) and run the four tests: page-header size, a 16-by-16-pixel thumbnail, one color, and light and dark backgrounds. Document what fails at each. Sketch or describe a simplified small version, and write the one-line rule that says when to use it.
*Tests:* logo stress tests; responsive lockups; specifying the version. *Difficulty:* ★★

**7.** Build a modular scale with a 15-pixel base and a ratio of 1.2, five steps up from the base. Assign the title, body, label, and note roles to sizes (you may step below the base). View the result at actual size and decide whether the gap between the label and body sizes is visible. If it isn't, what would you change: the ratio, the assignments, or the weight stops?
*Tests:* building a controlled hierarchy from a constraint. *Difficulty:* ★★

### Synthesis

**8.** Run the two-version comparison on your own portfolio header or project summary: one version with colored headings everywhere, one with a single accent and neutral body text. Ask at least three readers which heading they noticed first and whether they could identify the source with the banner removed. Report what they said, then write the *system rule* you would change and show it applied to a second surface.
*Tests:* the full worked-example method; fixing rules rather than files. *Difficulty:* ★★★

**9.** Write a one-page identity specification for a project: color roles with a value per surface and the contrast each achieves, type roles on a named scale with weight stops, and logo versions with minimum widths and permitted color variants. Then hand the specification to a classmate, or to an AI tool, with the instruction "make a one-page summary following this spec." Compare the result with your intent and revise the spec wherever the reader had to guess.
*Tests:* specification as a contract that prevents improvisation. *Difficulty:* ★★★

### Challenge

**10.** This chapter's most contestable claim is that a single restrained accent serves readers better than colored headings. Design a small study that could prove it wrong. Specify the documents (short or long, linear or navigational), the tasks (find the primary action, find a named section, identify the source), what you'd measure, and which result would overturn the claim. Then argue which result you actually expect, and why.
*Tests:* the pop-out mechanism and its limits; making a design claim falsifiable. *Difficulty:* ★★★★

**11.** Find one color pair that passes WCAG 2's 4.5 to 1 but that you find hard to read, and one pair that fails but reads comfortably. (Hint: look among dark color pairs and very thin type.) Using the structure of the formula, including the 0.05 flare term and the fact that the ratio ignores which color is in front, propose an explanation for each mismatch. What would a better contrast measure need to account for?
*Tests:* understanding the formula well enough to see its blind spots. *Difficulty:* ★★★★
