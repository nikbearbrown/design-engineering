# Lab 07 · Put a real human decision inside the copy review

**In-class worked example · Nik Bear · about 20 minutes.** This is not the student hand-in.

[Optional projection deck for the live lab](../lab-decks/week-07-consistency-across-channels-neu.html)

## 1. Executive summary

Build a stop point in the Jung AI workflow so a draft interpretation cannot advance on the strength of a fabricated quote. The person reviewing the draft should be able to decide what happens after seeing the evidence.

## 2. Introduction: what already exists

**The project:** Jung AI is a local prototype for reviewing the apparent brand voice of a piece of writing. Madison is the AI toolkit we use to work on that project.

The original pipeline extracts phrases, scores styles, and runs a coach when an intended style is supplied. Its own stand-in tests show that an invented quote can stop extraction. This lab adds a clearly named classroom checkpoint for human judgment after literal presence is checked.

**Connection to Nina’s lecture:** [Brand consistency across channels](../chapters/design-theory/spring-2027/10-brand-consistency-across-channels.md), Week 10 in the current design lecture sequence. In Madison, apply the same rule to a line of copy: keep the evidence and its limits intact when the claim moves from draft to release. No prior lab is required.

## 3. Methods: how we’ll do it

**Starting data, supplied here:** Fictional approved input: ‘Tear up the playbook, then check the evidence with us. Compare each draft against the same evidence and write down the method so the next editor can repeat the review.’ Candidate A: ‘check the evidence with us’. Candidate B: ‘conquer every obstacle’. No target style is needed for this evidence gate.

**Tools and access:** Use `Madison plan-a-demo` in a supported assistant to draft or critique. Keep a scratch note or whiteboard for the comparison and final decision. No paid API credits, prior files, or clone are required for the in-page walkthrough. An actual Madison run needs an accessible host; if unavailable, work through the supplied example by hand and mark Madison **not run**.

**Work it live:**

1. Write the flow on paper: submitted copy → proposed quote and reading → exact phrase check → person reviews meaning → keep, revise, or stop. Set the output scope to a local draft; nothing posts.
2. Ask Madison to propose one literal phrase and a tentative reading. Reuse the two supplied candidates as deterministic controls. Check them against the draft, not against the model’s explanation.
3. For A, record who decides if the phrase actually supports the reading. For B, record the stop and do not advance. Keep the evidence and disposition together.

**What to record:** Keep a short row with input or case, where it came from (provided fictional example, saved Jung AI result, or new observation), what actually ran, and your decision. Do not collect personal details.

**Copyable instruction for Madison** (include this lab’s starting data):

```text
Madison, propose one quote and one tentative style interpretation. Return the exact phrase, the reason, and whether it needs human review. Do not approve, send or publish anything.
```

Optional local replay: `python3 labs/workbench/run.py 07` from the course folder. This is classroom code, not a fresh run of the original scorer.

## 4. Evaluation: how we’ll tell if it works

- **Pass:** The workflow records a named human review for A after the literal check. B stops at the source check and does not reach approval.
- **Fail or revise:** An absent quotation that reaches approval, or a model that signs off on its own work, fails the design.
- **Worked outcome to compare against:** Example record: quote present; exactness verified; relevance pending review by the editor. The invented quote is blocked.

**Next:** [Open the separate student assignment](../assignments/07-agentic-systems.md). Students use the same method on their own project. The output of this demonstration is not their submission.

## Brand consistency exercises

These exercises accompany the Week 10 design reading. This lab file and its companion slides retain their original Week 07 numbering. The exercises are separate from the classroom walkthrough and do not change the graded assignment.

### Warm-up

**1.** Take three short brand messages from real products (headlines, app-store descriptions, or posts). For each, write down one thing a reader would reasonably assume about the product's scope that the message never states. Name the omission that produced each assumption.
*Tests:* implicature; omissions as information. *Difficulty:* ★

**2.** Apply the "decides cases" test to three principles: "Be authentic," "Put the reader first," and one specific principle of your own. For each, write two candidate sentences for the same short channel and say whether the principle picks one. Rewrite any principle that fails.
*Tests:* principles as decisions under pressure. *Difficulty:* ★

**3.** A demo shows a tool succeeding on 9 of 10 examples. Compute the 95 percent Wilson interval and the simple interval $\hat p \pm 1.96\sqrt{\hat p(1-\hat p)/n}$. Report both, and explain in two sentences why they differ.
*Tests:* quantifying "don't generalize from one trial"; why the simple formula fails with small samples. *Difficulty:* ★

### Application

**4.** Write a three-principle constitution for your own project. Give each principle a forbidden move and an acceptable adaptation, in a table like this chapter's. Mark any adaptation that is a judgment call and say what it depends on.
*Tests:* the triplet as a rules-and-standards hybrid. *Difficulty:* ★★

**5.** Run the deletion test on your project's main claim. Break the longest version into phrases, delete each one, and classify it as load-bearing or compressible, with a one-line reason. Then write the shortest version that keeps every load-bearing phrase.
*Tests:* the deletion test; separating load-bearing limits from detail. *Difficulty:* ★★

**6.** Find a real product launched across at least three channels (for example, a website, a launch post, and a demo video). Write down the promise each channel makes. Identify any channel that silently implies broader coverage than the others, and point to the words or omissions responsible.
*Tests:* cross-channel comparison; detecting silent broadening. *Difficulty:* ★★

**7.** Build a verb ladder for your project's main capability: list at least six verbs from narrowest scope to broadest (for example, *compares, checks, flags, detects, catches, verifies, guarantees*). Mark the strongest verb your evidence supports and explain what evidence would be needed to move one rung higher.
*Tests:* verb choice as scope. *Difficulty:* ★★

### Synthesis

**8.** Give your three-principle constitution and a written decision rule to both a classmate and an AI tool. Ask each to produce a project page summary, a demo-slide line, and a short announcement for your project. Run the two reader questions on all six outputs. Revise your rule wherever either the person or the AI broadened the claim, and report which kinds of broadening each produced.
*Tests:* writing rules a second designer can apply; the full worked-example method. *Difficulty:* ★★★

**9.** Interbrand's methodology page states that brands following its framework have outperformed their peers. Write a one-page audit of that claim using Week 09's methods: what you would need to know about the comparison group, the selection of brands, the outcome measure, and who conducted the analysis. Design the comparison that would convince you, and say whether it could realistically be run.
*Tests:* separating context from evidence; auditing an outcome claim. *Difficulty:* ★★★

### Challenge

**10.** This chapter's most contestable claim is that a short constitution of anchored principles serves cross-channel consistency better than a detailed rulebook. Choose a setting where you think the opposite is true, such as a regulated industry, a large team with high turnover, or an AI tool writing hundreds of posts. Make the strongest case for the rulebook there, then design a study that would decide between the two approaches.
*Tests:* the rules-versus-standards trade-off applied to brand consistency. *Difficulty:* ★★★★

**11.** Sometimes a claim can't survive compression at all: every version short enough for the channel either drops a load-bearing limit or becomes unreadable. Find or construct such a case. Argue whether the right decision is to bend the channel (for example, a thread instead of one post), to make a narrower claim that does fit, or not to use that channel for this claim. What principle would you add to the constitution to cover the case?
*Tests:* the limits of adaptation; extending a constitution. *Difficulty:* ★★★★

## Optional sources and verification

- [Original Jung AI artifact](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/04-scale-and-intelligence/pipeline/jung.py)
- [Recorded evidence and scope of verification](workbench/original-evidence.html?week=07)
- [Instructor verification record](workbench/UPSTREAM.md)
- **What the original work does not establish:** The stand-in proves control flow; live one-reading output proves the scorer ran, not that the interpretation was accurate.
