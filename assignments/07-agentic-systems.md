# Week 7 assignment · Conduct a bounded AI loop

[Chapter](../chapters/07-agentic-systems.md) · [Nina’s lecture](../lectures/07-agentic-systems.html) · [Nik Bear’s worked example](../labs/07-agentic-systems.md) · [Grading guide](README.md)

**When:** One week after the in-class lab. Canvas confirms the date. **Points:** 100 (80 core + up to 20 relative quality).

## Why you’re doing this

Run one bounded AI workflow and show where a person inspects the output, makes a decision, or stops the work. In the lab, Nik Bear demonstrates a simplified version on Jung AI. Use the same method on your own project or an approved variant. Do not submit the class demo unchanged.

## How to start and what to do

1. **Start.** Choose a single low-stakes task. Write permitted inputs, outputs, stop rule and who owns the decision.
2. **Build.** Diagram the loop and decide where inspection must happen before you run it.
3. **Check.** Run one AI step, preserve its output and show what a human changed, declined or accepted and why.
4. **Package.** Submit a diagram, trace, stop/recovery example and one changed next action.

Suggested pacing: first two days, lock the input and scope; middle of the week, make and check the artifact; final two days, revise, verify access and prepare evidence. Use the smallest case that can test the idea. If a tool is unavailable, label any substitute or simulation.

## Choose an implementation route

- **Creative:** Run an AI-assisted copy or critique step inside an approved workflow.
- **Creative Engineer:** Connect one bounded AI step to a prototype with a review state.
- **Engineering:** Run an agent against fixtures with an explicit tool allowlist and stop rule.

The evidence standard is identical. A design route can show a real supervised AI step separately from a clickable prototype; identify that boundary. A technical route still needs a reviewer-facing task, state, or outcome.

## What to submit

Use one document or repo landing page with named links in this order: **artifact**, **input and output**, **check or observation**, **decision/revision**, and **contribution note**. Include the versions or exact steps needed by an unfamiliar reviewer. Share privately if appropriate. Remove personal data, access tokens and unrelated chat history. Before you submit, open the links as a reviewer and verify that your claims correspond to something they can inspect.

## Core rubric · 80 points

| Criterion | Evidence for full credit | Points |
| --- | --- | ---: |
| Bounded contract | Document permitted inputs, outputs, owner and a stop condition. | 20 |
| Actual step and trace | Record a real bounded step with redacted input and output. | 20 |
| Human checkpoint | Show the point where a human inspected the evidence and made a decision. | 20 |
| Next action justified by evidence | Show how that decision changed or stopped the next action. | 20 |

For each row: **20** if the listed evidence is complete, usable and checkable; **15** if substantially met with a minor gap; **10** if partially met or hard to reproduce; **5** if there is a fragment or assertion with little usable evidence; **0** if absent or inaccessible. Completion cannot be inferred from polish.

## Relative quality · up to 20 points

**What stands out for this assignment:** The checkpoint prevents or corrects a meaningful issue instead of merely acknowledging it.

Use the class comparison bands in the [grading guide](README.md) (5 / 10 / 15 / 20; zero if no evidence). Compare the quality and rationale of the work, not how much code, how many screens, or which tools were used.

## Before hand-in

- Can a person open and inspect the artifact without asking you for access?
- Is it clear what you did, what AI did, and what you verified?
- Have you separated actual behavior from simulations, aspirations and assumptions?
