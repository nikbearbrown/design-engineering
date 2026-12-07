# Week 11 assignment · Document an interpretable failure

[Chapter](../chapters/11-operational-constraints.md) · [Nina’s lecture](../lectures/11-operational-constraints.html) · [Nik Bear’s worked example](../labs/11-operational-constraints.md) · [Grading guide](README.md)

**When:** One week after the in-class lab. Canvas confirms the date. **Points:** 100 (80 core + up to 20 relative quality).

## Why you’re doing this

Make failures understandable: keep private data out of logs, preserve enough evidence to investigate, and explain what the system could not verify. In the lab, Nik Bear demonstrates a simplified version on Jung AI. Use the same method on your own project or an approved variant. Do not submit the class demo unchanged.

## How to start and what to do

1. **Start.** Choose a safe failure mode and write down what must not enter the log.
2. **Build.** Run the case and save a minimum redacted trace. Differentiate blocked, failed and unknown where applicable.
3. **Check.** Produce an explanation that leads to the next action, and have a peer explain the event back.
4. **Package.** Submit before/after states, the trace, a privacy note and one limitation with a next check.

Suggested pacing: first two days, lock the input and scope; middle of the week, make and check the artifact; final two days, revise, verify access and prepare evidence. Use the smallest case that can test the idea. If a tool is unavailable, label any substitute or simulation.

## Choose an implementation route

- **Creative:** Review an oversharing risk and rewrite the user-facing status.
- **Creative Engineer:** Inspect a redacted trace and show how UI distinguishes blocked, failed and unknown.
- **Engineering:** Replay a safe failure fixture and explain the trace without exposing private data.

The evidence standard is identical. A design route can show a real supervised AI step separately from a clickable prototype; identify that boundary. A technical route still needs a reviewer-facing task, state, or outcome.

## What to submit

Use one document or repo landing page with named links in this order: **artifact**, **input and output**, **check or observation**, **decision/revision**, and **contribution note**. Include the versions or exact steps needed by an unfamiliar reviewer. Share privately if appropriate. Remove personal data, access tokens and unrelated chat history. Before you submit, open the links as a reviewer and verify that your claims correspond to something they can inspect.

## Core rubric · 80 points

| Criterion | Evidence for full credit | Points |
| --- | --- | ---: |
| Minimal redacted trace | Show a relevant event trace with sensitive content minimized or redacted. | 20 |
| Clear state interpretation | Explain the real state and next action without inventing certainty. | 20 |
| Peer check and revision | Record a peer’s interpretation and one change that addresses a gap. | 20 |
| Remaining risk and scope | Specify which risk remains and how you would check it next. | 20 |

For each row: **20** if the listed evidence is complete, usable and checkable; **15** if substantially met with a minor gap; **10** if partially met or hard to reproduce; **5** if there is a fragment or assertion with little usable evidence; **0** if absent or inaccessible. Completion cannot be inferred from polish.

## Relative quality · up to 20 points

**What stands out for this assignment:** A reader can reconstruct enough to act without being given private or irrelevant information.

Use the class comparison bands in the [grading guide](README.md) (5 / 10 / 15 / 20; zero if no evidence). Compare the quality and rationale of the work, not how much code, how many screens, or which tools were used.

## Before hand-in

- Can a person open and inspect the artifact without asking you for access?
- Is it clear what you did, what AI did, and what you verified?
- Have you separated actual behavior from simulations, aspirations and assumptions?
