# Lab 03 · Choose whether the result should lead with a label or evidence

**In-class worked example · Nik Bear · about 20 minutes.** This is not the student hand-in.

[Optional projection deck for the live lab](../lab-decks/week-03-jungian-archetypes-as-a-design-lens-neu.html)

## 1. Executive summary

Decide what a brand editor should see first when repeated Jung AI readings disagree. The design choice matters because a single headline may hide uncertainty that should change whether the editor acts.

## 2. Introduction: what already exists

**The project:** Jung AI is a local prototype for reviewing the apparent brand voice of a piece of writing. Madison is the AI toolkit we use to work on that project.

The original Jung AI tool reports more than a lead label: it can show three readings and their spread. One saved example used the same public website text from IKEA, a furniture retailer. We are comparing two layouts for the same information, not evaluating what IKEA’s brand really is.

**Connection to Nina’s lecture:** [Jungian brand archetypes](../chapters/design-theory/spring-2027/03-jungian-brand-archetypes.md). No prior lab is required.

## 3. Methods: how we’ll do it

**Starting data, supplied here:** The archived excerpt itself is not needed for this layout comparison. All three readings put Creator first; that style emphasizes making or originality. Run 1: 58, Confused, lead of 13 points. Run 2: 74, Single, lead of 22. Run 3: 56, Mixed, lead of 10. Single means one style leads; Mixed means two are prominent; Confused means neither condition is clear. Those are current tool categories.

**Tools and access:** Use `Madison defend-a-design` in a supported assistant to draft or critique. Keep a scratch note or whiteboard for the comparison and final decision. [Open the optional browser demo](workbench/original-evidence.html?week=03). No paid API credits, prior files, or clone are required for the in-page walkthrough. An actual Madison run needs an accessible host; if unavailable, work through the supplied example by hand and mark Madison **not run**.

**Work it live:**

1. Draw two equal-size cards. Card A says ‘Creator led each time’ first; Card B shows the three readings first. Put the same numbers, labels and next action on both.
2. Ask Madison to make the strongest case for each order. Keep the decision yours; name a task criterion before looking for a preference.
3. Ask a viewer, ‘Did all three runs give the same category, and should the editor act on one of them?’ Record the first answer and card order. If no viewer is present, mark it as a plan, not a finding.

**What to record:** Keep a short row with input or case, where it came from (provided fictional example, saved Jung AI result, or new observation), what actually ran, and your decision. Do not collect personal details. If a peer is available, write down their first response and whether you gave them a hint. Otherwise mark the human check **not run** or explicitly label a solo walkthrough.

**Copyable instruction for Madison** (include this lab’s starting data):

```text
Madison, defend a label-first and a readings-first layout for these same three replayed results. Tell me the strongest tradeoff and what observation would justify changing the order. Do not decide which a person finds easier.
```

## 4. Evaluation: how we’ll tell if it works

- **Pass:** The reader can report that Creator stayed first but the category changed. If they infer a stable category from the headline, that layout needs revision for this task.
- **Fail or revise:** Different content or different buttons between A and B prevent us from attributing any difference to hierarchy alone.
- **Worked outcome to compare against:** The worked choice is readings first for a first-time review. Keep label first as a candidate for repeat users if they still recognize the variation.

**Next:** [Open the separate student assignment](../assignments/03-identity-information-architecture.md). Students use the same method on their own project. The output of this demonstration is not their submission.

## 5. From archetype reading to an AI lab

Read the [design chapter](../chapters/design-theory/spring-2027/03-jungian-brand-archetypes.md) before running this activity. The lecture teaches what an archetype can and cannot tell you. The lab tests how a design communicates a reading and its limits.

1. **Freeze the evidence.** Keep all three archived readings, the same actions, and the same tool definitions on both cards. The headline and hierarchy are the only intentional differences. Choose one question a peer must answer without coaching.
2. **Draft competing readings by hand.** From the four fictional upload messages in the chapter, mark promise, address, or recovery before writing an archetype label. State one clue each plausible label does not explain. Then ask Madison to challenge the alternatives using just those lines. A generated reading is a proposal, not a human vote.
3. **Use matched observations for agreement.** Two independent readers label the same items using the same choices. Save both independent labels before showing them to one another. Count matched pairs, report each reader’s label totals, and calculate (p_o), (p_e), and Cohen’s (kappa) only when defined. For a small class sample, report the denominator and treat the result as a rehearsal, not a claim about audiences or IKEA.

| Item | Exact signal | Reader A | Reader B | Evidence against the provisional label |
| --- | --- | --- | --- | --- |
| [case ID] | [verbatim or locator] | [independent label] | [independent label] | [one observable clue] |

**Keep the two measures separate.** The archived three model runs show replay variation, not inter-rater agreement. The paired human exercise asks whether people can reproduce a reading on the same items. Don’t mix the two into one kappa. If the only available evidence is an unrun test plan, say so.

## 6. Chapter 3 exercises

### Exercises: Warm-up

**1.** Return to the four upload messages at the start of the chapter. For each message, name the signal (promise, address, or recovery) that carries most of its character, and give one provisional archetype. Then write two sentences on what Message A's plainness communicates and why readers might disagree about it.
*Tests:* inferring character from behavior rather than aesthetics. *Difficulty:* ★

**2.** Pick two archetypes from opposite ends of one of the Mark and Pearson motivational axes. For each, write a one-sentence recovery message for the same failure: a user's payment didn't go through. Then name what each message gives up to get what it offers.
*Tests:* archetypes as behavior; the opposed-pairs structure of the scheme. *Difficulty:* ★

**3.** In your own words, explain Jung's distinction between an archetype's form and its content using the crystal analogy. Then give one example of a designer mistaking the axis for the crystal.
*Tests:* the form/content distinction and why it matters for design practice. *Difficulty:* ★

### Exercises: Application

**4.** Rewrite the studio's three moments (first task, failure, second attempt) for a third direction: Hero, in Mark and Pearson's sense. Identify the moment where the Hero fits worst, and explain why using the chapter's account of what each direction optimizes for.
*Tests:* comparing readings at specific moments; the failure moment as diagnostic. *Difficulty:* ★★

**5.** Choose one real touchpoint from a product you use: a checkout page, an onboarding email, an error message, a cancellation flow. Run steps 1 through 4 of the protocol. Your write-up must include the three underlined signals, two plausible archetypes, and the specific signal each archetype struggles to explain.
*Tests:* the protocol, especially naming a reading's weak spot. *Difficulty:* ★★

**6.** Find a real brand message that uses the word "hero" or casts someone as one. Decide whether it follows Mark and Pearson's sense (the brand pushes you to achieve) or Miller's (the customer is the hero and the brand is the guide), or whether it casts the company as the protagonist. Quote no more than one short line, and point to the behavior that decides it.
*Tests:* behavioral definitions for labels that drift. *Difficulty:* ★★

**7.** Two readers blind-label twenty touchpoints as Sage or Everyman. Reader A chooses Sage 12 times; Reader B chooses Sage 10 times; both choose Sage on the same 8 touchpoints. Build the agreement table, then compute $p_o$, $p_e$, and $\kappa$. Use the Landis and Koch benchmarks to describe the result, and say in one sentence whether it should change a design decision.
*Tests:* computing and interpreting chance-corrected agreement. *Difficulty:* ★★

### Exercises: Synthesis

**8.** With a partner, choose one concrete moment from each of your own projects. Each of you sketches two interpretations of your own moment *before* naming any archetype. Mix all sketches, remove identifying information and intended labels, and ask two readers who did not make them to label the same set independently. Compare labels, compute raw agreement and kappa for that paired set if defined (or pool with another group using the same protocol), and write a paragraph on what your disagreements revealed about the interpretations.
*Tests:* form before name; blind comparison; honest reporting of small-sample agreement. *Difficulty:* ★★★

**9.** Write a one-page recommendation to the hypothetical studio choosing its character direction. Ground the choice in the verbs of the brief, the three-moment comparison, and at least one honesty constraint on the copy. End with a "what would change my mind" paragraph that names a specific, observable piece of evidence.
*Tests:* deciding by the intended relationship; making a decision falsifiable. *Difficulty:* ★★★

### Exercises: Challenge

**10.** The chapter's most contestable claim is that archetype vocabulary carries information beyond what readers project onto it. Design a study that could show it doesn't. Specify the stimuli (which touchpoints, from how many brands), the readers, the comparison, and the result that would count as failure. Then argue whether a design team should keep using archetypes if the study came out the way you fear, and what, if anything, should replace them.
*Tests:* applying the Forer effect and chance correction to the vocabulary itself. *Difficulty:* ★★★★

**11.** The chapter claims the recovery moment is the most diagnostic of the three signals. Find a real case, or build a careful argument for a class of products, where it isn't: where the promise or the address reveals character more reliably than recovery does. What does your case suggest about when the chapter's claim holds?
*Tests:* critically examining the chapter's account of why failure is the loudest signal. *Difficulty:* ★★★★

## Optional sources and verification

- [Original Jung AI artifact](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/04-scale-and-intelligence/runs/analysis.json)
- [Recorded evidence and scope of verification](workbench/original-evidence.html?week=03)
- [Instructor verification record](workbench/UPSTREAM.md)
- **What the original work does not establish:** Historical replay is not a new model run and does not itself establish which layout is easier to use.
