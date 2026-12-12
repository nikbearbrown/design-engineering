# Lab 11 · Explain a failure without exposing the draft

**In-class worked example · Nik Bear · about 20 minutes.** This is not the student hand-in.

[Optional projection deck for the live lab](../lab-decks/week-11-copyright-awareness-and-asset-provenance-neu.html)

## 1. Executive summary

Make Jung AI tell a writer what happened and what to do next without putting their submitted copy in the event log. A reviewer should be able to tell refusal, service failure and inconclusive results apart.

## 2. Introduction: what already exists

**The project:** Jung AI is a local prototype for reviewing the apparent brand voice of a piece of writing. Madison is the AI toolkit we use to work on that project.

The original local server records fields like status, run ID and elapsed time. The tested normal and rejected paths did not include the synthetic draft in that log. Jung AI can reject input before scoring, fail to finish scoring, or complete a run with no clear lead. These are different experiences.

**Connection to Nina’s lecture:** [Copyright and asset provenance](../chapters/design-theory/spring-2027/11-copyright-and-asset-provenance.md). The lecture explains what a reviewer needs to reconstruct an asset decision. The lab applies the same principle to a run log: preserve the evidence needed to explain the outcome without exposing private material. No prior lab is required.

## 3. Methods: how we’ll do it

**Starting data, supplied here:** Three records for this exercise: A: input, too_short, no scoring; B: scoring, unavailable, no result; C: interpretation, unknown, a result exists but no clear lead. Use a fictional private-text sentinel, ‘CLASSROOM PRIVATE DRAFT’, to test that the log excludes it. B and C are teaching case descriptions, not claims of three verified server runs.

**Tools and access:** Use `Madison write-a-results-report` in a supported assistant to draft or critique. Keep a scratch note or whiteboard for the comparison and final decision. No paid API credits, prior files, or clone are required for the in-page walkthrough. An actual Madison run needs an accessible host; if unavailable, work through the supplied example by hand and mark Madison **not run**.

**Work it live:**

1. Write one redacted record for each case: case ID, stage, status, reason. Omit source text, person identity and model transcript.
2. Ask Madison to draft a reader-facing message using only those fields. Inspect whether each message describes the state accurately and gives an action appropriate to it.
3. Search the local trace for the sentinel; it should not appear. Ask a reviewer what happened in each case, or answer from the written cases in a solo walkthrough.

**What to record:** Keep a short row with input or case, where it came from (provided fictional example, saved Jung AI result, or new observation), what actually ran, and your decision. Do not collect personal details. If a peer is available, write down their first response and whether you gave them a hint. Otherwise mark the human check **not run** or explicitly label a solo walkthrough.

**Copyable instruction for Madison** (include this lab’s starting data):

```text
Madison, turn these three minimum-field event records into three one-sentence statuses and next actions. Do not infer missing copy or say the system decided that a person is wrong.
```

Optional local replay: `python3 labs/workbench/run.py 11` from the course folder. This is classroom code, not a fresh run of the original scorer.

## 4. Evaluation: how we’ll tell if it works

- **Pass:** The trace excludes the sentinel, all three statuses remain distinguishable, and a reader can explain what to do next.
- **Fail or revise:** Tentative ‘unknown’ rendered as a negative verdict, upstream failure confused with rejected input, or raw copy present in the trace fails.
- **Worked outcome to compare against:** Example C: ‘There’s no clear lead in this reading. Review the quoted wording before deciding.’ This is not a broad privacy audit.

**Next:** [Open the separate student assignment](../assignments/11-operational-constraints.md). Students use the same method on their own project. The output of this demonstration is not their submission.

## Copyright and provenance exercises

These exercises accompany the design reading. They do not change the live Jung AI walkthrough or the graded assignment.

### Warm-up

**1.** In your own words, explain why "it was publicly visible online" doesn't answer the question "what permits this use?" Your answer should use the idea that copyright attaches automatically and the phrase *the default is that you may not*.
*Tests:* the default-rights mechanism. *Difficulty:* ★

**2.** Summarize the Warhol case in four sentences: the original permission, the new use, what the Court decided, and what the case teaches about permission and use. Then name one way the 2016 use differed from the 1984 use, and one way it was the same.
*Tests:* permission as scoped to a use. *Difficulty:* ★

**3.** Take one Creative Commons-licensed image from a real source. Write its correct attribution using title, author, source, and license, and list every condition the license imposes on a public portfolio use.
*Tests:* reading conditions, not just the license badge. *Difficulty:* ★

### Application

**4.** Choose three assets from one of your own projects. Run the four questions on each and write a provenance record in the format from the worked example. Mark each one cleared for this use, needs review, or replace, with a one-line justification.
*Tests:* the full four-question practice on real assets. *Difficulty:* ★★

**5.** Find the current terms of use for a generative image or music service you might use. Locate the clauses on output ownership, similarity of outputs, and restrictions on use. Write a short memo separating what the terms say from what they can't settle (copyright existence and third-party rights).
*Tests:* the three-question split for generated assets. *Difficulty:* ★★

**6.** Find a music track offered as "free" or "royalty-free" on a real site. Determine what the word means on that site, whether the terms address both the musical work and the sound recording, and whether a public portfolio video is covered. Save dated evidence of what you found.
*Tests:* unpacking "free"; the two music copyrights. *Difficulty:* ★★

**7.** Your team estimates that replacing an uncertain image now costs 3 hours and replacing it after publication would cost 20 hours. Compute the breakeven probability. Then estimate, with reasons, whether the probability of a problem is above or below it for (a) an image traced to a stock library with a saved license and (b) an image found on a social media repost.
*Tests:* the cost-asymmetry reasoning. *Difficulty:* ★★

### Synthesis

**8.** Take a complete project you plan to publish. Build an asset inventory (every image, clip, font, track, and generated element) with a provenance record for each. For every "needs review" or "replace," produce the alternative version. Then hand the inventory to a classmate and ask them to replay three decisions without asking you anything. Revise wherever they couldn't.
*Tests:* replayable decisions; making alternatives before the crisis. *Difficulty:* ★★★

**9.** Choose a real logo, icon, or illustration created with a generative tool. Using the three-question split, write a recommendation on whether it's suitable as a brand mark, as opposed to a supporting illustration. Address copyright, terms, and third-party rights separately, and say what evidence would change your recommendation.
*Tests:* use-specific clearance; the difference between using and owning. *Difficulty:* ★★★

### Challenge

**10.** This chapter's most contestable practical claim is that every asset in a public project deserves a written provenance record. Argue the opposite: design a lighter-weight practice for a student portfolio that captures most of the protection at a fraction of the effort. Specify which questions you would skip for which kinds of assets, and identify the scenario in which your lighter practice fails worst.
*Tests:* weighing process cost against risk. *Difficulty:* ★★★★

**11.** Provenance standards like C2PA record history but don't establish permission. Design a provenance record for an AI-assisted asset that would let a reviewer answer all three generated-asset questions, then identify which fields could be captured automatically by tools and which require a human judgment. Where should the record live so it survives the file being exported, re-saved, and re-uploaded?
*Tests:* separating provenance from permission; designing records that survive real workflows. *Difficulty:* ★★★★

## Optional sources and verification

- [Original Jung AI artifact](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06a-wrap-your-tool/app/server.py)
- [Recorded evidence and scope of verification](workbench/original-evidence.html?week=11)
- [Instructor verification record](workbench/UPSTREAM.md)
- **What the original work does not establish:** Absence of raw copy in this tested server log does not prove privacy across crash paths, providers or all logs.
