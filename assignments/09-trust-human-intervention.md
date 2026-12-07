# Week 9 assignment · Design an approval and recovery boundary

[Chapter](../chapters/09-trust-human-intervention.md) · [Nina’s lecture](../lectures/09-trust-human-intervention.html) · [Nik Bear’s worked example](../labs/09-trust-human-intervention.md) · [Grading guide](README.md)

**When:** One week after the in-class lab. Canvas confirms the date. **Points:** 100 (80 core + up to 20 relative quality).

## Why you’re doing this

Design what happens when an agent must stop, ask permission, or hand off, and show what the reviewer needs to make a decision. In the lab, Nik Bear demonstrates a simplified version on Jung AI. Use the same method on your own project or an approved variant. Do not submit the class demo unchanged.

## How to start and what to do

1. **Start.** Mark which steps are reversible, which need human approval, and which must remain out of scope.
2. **Build.** Build an approval state giving the reviewer owner, action, scope, evidence and decline or revise options.
3. **Check.** Walk through one permitted input and one blocked or uncertain input. Record outcomes, including when nothing should happen.
4. **Package.** Submit the gate design, two runs, a decision receipt and an explanation of how a disagreement is handled.

Suggested pacing: first two days, lock the input and scope; middle of the week, make and check the artifact; final two days, revise, verify access and prepare evidence. Use the smallest case that can test the idea. If a tool is unavailable, label any substitute or simulation.

## Choose an implementation route

- **Creative:** Design the approval and recovery states and walk through them.
- **Creative Engineer:** Implement a confirmation and recovery path.
- **Engineering:** Enforce permission and handoff in a fixture run; expose the result to the user.

The evidence standard is identical. A design route can show a real supervised AI step separately from a clickable prototype; identify that boundary. A technical route still needs a reviewer-facing task, state, or outcome.

## What to submit

Use one document or repo landing page with named links in this order: **artifact**, **input and output**, **check or observation**, **decision/revision**, and **contribution note**. Include the versions or exact steps needed by an unfamiliar reviewer. Share privately if appropriate. Remove personal data, access tokens and unrelated chat history. Before you submit, open the links as a reviewer and verify that your claims correspond to something they can inspect.

## Core rubric · 80 points

| Criterion | Evidence for full credit | Points |
| --- | --- | ---: |
| Scope and owner | State who may approve what, in what scope, and which actions remain prohibited. | 20 |
| Two contrasting outcomes | Demonstrate one permitted and one stopped, unknown or recovery outcome. | 20 |
| Evidence visible to reviewer | Show the underlying evidence before the approval control. | 20 |
| Decision and recovery record | Record the decision, whether any action occurred, and the route for decline or revision. | 20 |

For each row: **20** if the listed evidence is complete, usable and checkable; **15** if substantially met with a minor gap; **10** if partially met or hard to reproduce; **5** if there is a fragment or assertion with little usable evidence; **0** if absent or inaccessible. Completion cannot be inferred from polish.

## Relative quality · up to 20 points

**What stands out for this assignment:** A person can make an informed, bounded decision rather than clicking approval blindly.

Use the class comparison bands in the [grading guide](README.md) (5 / 10 / 15 / 20; zero if no evidence). Compare the quality and rationale of the work, not how much code, how many screens, or which tools were used.

## Before hand-in

- Can a person open and inspect the artifact without asking you for access?
- Is it clear what you did, what AI did, and what you verified?
- Have you separated actual behavior from simulations, aspirations and assumptions?
