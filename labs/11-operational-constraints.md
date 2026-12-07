# Lab 11 · Explain a failure without exposing the draft

**In-class worked example · Nik Bear · about 20 minutes.** This is not the student hand-in.

[Optional projection deck for the live lab](../lab-decks/week-11-copyright-awareness-and-asset-provenance-neu.html)

## 1. Executive summary

Make Jung AI tell a writer what happened and what to do next without putting their submitted copy in the event log. A reviewer should be able to tell refusal, service failure and inconclusive results apart.

## 2. Introduction: what already exists

**The project:** Jung AI is a local prototype for reviewing the apparent brand voice of a piece of writing. Madison is the AI toolkit we use to work on that project.

The original local server records fields like status, run ID and elapsed time. The tested normal and rejected paths did not include the synthetic draft in that log. Jung AI can reject input before scoring, fail to finish scoring, or complete a run with no clear lead. These are different experiences.

**Connection to Nina’s lecture:** [Show what happened without exposing private work](../lectures/week-11-copyright-awareness-and-asset-provenance-neu.html). No prior lab is required.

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

## Optional sources and verification

- [Original Jung AI artifact](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06a-wrap-your-tool/app/server.py)
- [Recorded evidence and scope of verification](workbench/original-evidence.html?week=11)
- [Instructor verification record](workbench/UPSTREAM.md)
- **What the original work does not establish:** Absence of raw copy in this tested server log does not prove privacy across crash paths, providers or all logs.
