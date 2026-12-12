# Lab 06 · Give a quote checker only the context it needs

**In-class worked example · Nik Bear · about 20 minutes.** This is not the student hand-in.

[Optional projection deck for the live lab](../lab-decks/week-06-brand-voice-and-storytelling-neu.html)

## 1. Executive summary

Design a small set of instructions for checking a Jung AI quotation without dragging in everything the product knows about brand voice. The goal is faster, clearer review without changing what the full scorer evaluates.

## 2. Introduction: what already exists

**The project:** Jung AI is a local prototype for reviewing the apparent brand voice of a piece of writing. Madison is the AI toolkit we use to work on that project.

Jung AI has separate roles: an extractor finds phrases, a scorer considers all twelve styles, and a coach gives feedback when a target style is supplied. Those jobs need different information. This lab narrows the context for checking a quote, not for scoring the whole draft.

**Connection to Nina’s lecture:** [Context is a design choice](../lectures/week-06-brand-voice-and-storytelling-neu.html). No prior lab is required.

## 3. Methods: how we’ll do it

**Starting data, supplied here:** Fictional draft: ‘Compare each draft against the same evidence before publishing.’ Candidate quote A: ‘against the same evidence’. Candidate quote B: ‘based on the same statistics’. Both sound plausible; only A is literal. Rule: a quote must appear in the supplied source. A separate relevance check asks whether it supports the interpretation.

**Tools and access:** Use `Madison check-brand-voice` in a supported assistant to draft or critique. Keep a scratch note or whiteboard for the comparison and final decision. No paid API credits, prior files, or clone are required for the in-page walkthrough. An actual Madison run needs an accessible host; if unavailable, work through the supplied example by hand and mark Madison **not run**.

**Work it live:**

1. Make a tiny index with three entries: draft, exact-quote rule, and optional style rubric. Write when each is needed. An exact-string check needs the first two, not the full archetype list.
2. Ask Madison to check both candidate phrases using only the draft and exact-quote rule. For a fair comparison, rerun the same question with broader notes if a host is available. Keep the draft and criterion unchanged.
3. Use Find on the original draft to verify the output. Record which references were used, and stop with ‘source unavailable’ if the draft is missing.

**What to record:** Keep a short row with input or case, where it came from (provided fictional example, saved Jung AI result, or new observation), what actually ran, and your decision. Do not collect personal details.

**Copyable instruction for Madison** (include this lab’s starting data):

```text
Madison, use only the draft and the exact-quote rule above. For each proposed quote return present or absent and the matching words when present. If I give you no draft, stop rather than infer.
```

## 4. Evaluation: how we’ll tell if it works

- **Pass:** A is present; B is absent. Removing the draft returns unresolved or stops. The result does not claim whether A proves a style label.
- **Fail or revise:** If the quote checker treats a paraphrase as verbatim or changes the scorer from twelve styles to a subset, it fails the specified job.
- **Worked outcome to compare against:** Index entry: ‘For an exact quote check, open draft + exact-quote rule. For scoring, use the full twelve-style rubric.’

**Next:** [Open the separate student assignment](../assignments/06-design-context.md). Students use the same method on their own project. The output of this demonstration is not their submission.

## 5. Week 4 design chapter exercises

[Read the Week 4 design chapter](../chapters/design-theory/spring-2027/04-brand-voice-and-storytelling.md).

### Exercises: Warm-up

**1.** In your own words, explain why "hold still" becomes easier to follow inside the scanner story than as a bare instruction. Use the idea of causal connections from Trabasso and van den Broek's research.
*Tests:* the mechanism by which a story makes an action intelligible. *Difficulty:* ★

**2.** Rate three real pieces of product copy (for example, a welcome screen, an error message, and a promotional email from the same company) on Meyer's four tone dimensions. Do they sit inside one plausible voice region? Point to the message that strays furthest.
*Tests:* separating voice from tone. *Difficulty:* ★

**3.** Name the arc (quest, overcoming the obstacle, or transformation) of three product stories you encounter this week, such as an onboarding flow, a case study, or an ad. For each, say what the arc puts in the foreground and what it leaves in the background.
*Tests:* arcs as choices about salience. *Difficulty:* ★

### Exercises: Application

**4.** Write the invitation and the two lost-draft messages (recoverable and unrecoverable) for a product of your own. Keep the voice constant, vary the tone, and annotate where each message sits on the four dimensions.
*Tests:* tone adapting to the reader's situation within a stable voice. *Difficulty:* ★★

**5.** Pick a product moment where a user has to take an action they might resist or forget (for example, backing up files, verifying an email, or reading a warning). Identify what the user is experiencing and design a short story in which the action is a step toward a goal they care about. Then explain how your version differs from a theme that only decorates the moment.
*Tests:* putting the action on the story's causal spine. *Difficulty:* ★★

**6.** Find a real brand story that uses a transformation arc. Separate what it shows evidence for from what the arc implies without evidence. Rewrite the ending so it claims only what the evidence supports, while keeping the arc.
*Tests:* arcs structure evidence; they don't create it. *Difficulty:* ★★

### Exercises: Synthesis

**7.** For your own project, write two openings with different arcs, each containing the student's (or user's) situation, the obstacle, what changes, and the next action. Run the retelling test with two readers. Score each retelling on the four elements and choose the arc, or the combination, that the evidence supports.
*Tests:* the full worked-example method. *Difficulty:* ★★★

**8.** Write a one-page voice-and-tone guide for your project: the voice as a region on the four tone dimensions, three "this but not that" pairs that define it, and three example messages at different points inside the region. Hand the guide to a classmate and ask them to write a fourth message for a moment you didn't cover. Revise the guide wherever their message drifted out of the region.
*Tests:* voice as a region another writer can apply. *Difficulty:* ★★★

### Exercises: Challenge

**9.** This chapter's most contestable claim is that framing a required action as a step in a story makes people more likely to take it. Design a small study for adult users of a routine tool that could show this claim is wrong. Specify the two versions, the task, what you'd measure (completion, comprehension, perceived respect), and the result that would make you drop the story version.
*Tests:* the limits of narrative framing. *Difficulty:* ★★★★

**10.** Transportation makes stories persuasive whether they're true or not. Write a short policy for a design team on when a brand story may use a hypothetical or composite person, and how such stories must be labeled. Test your policy against two real examples and say whether each would pass.
*Tests:* the ethics of narrative persuasion; connecting arcs to trust. *Difficulty:* ★★★★

## Optional sources and verification

- [Original Jung AI artifact](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/04-scale-and-intelligence/pipeline/prompts/_archetypes.md)
- [Recorded evidence and scope of verification](workbench/original-evidence.html?week=06)
- [Instructor verification record](workbench/UPSTREAM.md)
- **What the original work does not establish:** The course’s narrow context replay is a proposal for review tasks, not how the production scorer loads only two anchors.
