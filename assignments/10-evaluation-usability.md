# Week 10 assignment · Write tests that can fail

[Chapter](../chapters/10-evaluation-usability.md) · [Nina’s lecture](../lectures/10-evaluation-usability.html) · [Nik Bear’s worked example](../labs/10-evaluation-usability.md) · [Grading guide](README.md)

**When:** One week after the in-class lab. Canvas confirms the date. **Points:** 100 (80 core + up to 20 relative quality).

## Why you’re doing this

Write an automated check and a human usability test that can both fail, then use the results to decide what to revise. In the lab, Nik Bear demonstrates a simplified version on Jung AI. Use the same method on your own project or an approved variant. Do not submit the class demo unchanged.

## How to start and what to do

1. **Start.** Choose a consequential claim and define the expected pass and fail conditions before running.
2. **Build.** Construct one positive and one negative case. Run a deterministic check and preserve the exact result; if AI wrote a check, inspect and try it on the negative case.
3. **Check.** Run a qualitative task with a person; give them criteria but no desired answer. Capture behavior separately from your inference.
4. **Package.** Submit test cards, fixtures, outcomes and a revision or rationale for keeping the design.

Suggested pacing: first two days, lock the input and scope; middle of the week, make and check the artifact; final two days, revise, verify access and prepare evidence. Use the smallest case that can test the idea. If a tool is unavailable, label any substitute or simulation.

## Choose an implementation route

- **Creative:** Use a scripted check for a measurable property and run a peer usability task.
- **Creative Engineer:** Use an automated behavior check plus peer observation.
- **Engineering:** Test success and refusal/unknown fixtures and check whether a reviewer understands the output.

The evidence standard is identical. A design route can show a real supervised AI step separately from a clickable prototype; identify that boundary. A technical route still needs a reviewer-facing task, state, or outcome.

## What to submit

Use one document or repo landing page with named links in this order: **artifact**, **input and output**, **check or observation**, **decision/revision**, and **contribution note**. Include the versions or exact steps needed by an unfamiliar reviewer. Share privately if appropriate. Remove personal data, access tokens and unrelated chat history. Before you submit, open the links as a reviewer and verify that your claims correspond to something they can inspect.

## Core rubric · 80 points

| Criterion | Evidence for full credit | Points |
| --- | --- | ---: |
| Falsifiable criteria | State both claims, who checks them and what would count as failure before running. | 20 |
| Contrasting cases and results | Provide positive/negative fixtures, the check and the observed results. | 20 |
| Separate human check | Run a qualitative task and separate observation from inference. | 20 |
| Evidence-linked revision | Link the test results to a revision or a justified decision to keep the design. | 20 |

For each row: **20** if the listed evidence is complete, usable and checkable; **15** if substantially met with a minor gap; **10** if partially met or hard to reproduce; **5** if there is a fragment or assertion with little usable evidence; **0** if absent or inaccessible. Completion cannot be inferred from polish.

## Relative quality · up to 20 points

**What stands out for this assignment:** The checks can invalidate the claim and distinguish machine-verifiable facts from human judgment.

Use the class comparison bands in the [grading guide](README.md) (5 / 10 / 15 / 20; zero if no evidence). Compare the quality and rationale of the work, not how much code, how many screens, or which tools were used.

## Before hand-in

- Can a person open and inspect the artifact without asking you for access?
- Is it clear what you did, what AI did, and what you verified?
- Have you separated actual behavior from simulations, aspirations and assumptions?
