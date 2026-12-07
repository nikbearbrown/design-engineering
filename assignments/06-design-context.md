# Week 6 assignment · Build and evaluate a context index

[Chapter](../chapters/06-design-context.md) · [Nina’s lecture](../lectures/06-design-context.html) · [Nik Bear’s worked example](../labs/06-design-context.md) · [Grading guide](README.md)

**When:** One week after the in-class lab. Canvas confirms the date. **Points:** 100 (80 core + up to 20 relative quality).

## Why you’re doing this

Give an agent a short index to the right rules and verified sources, then test whether focused context improves the result. In the lab, Nik Bear demonstrates a simplified version on Jung AI. Use the same method on your own project or an approved variant. Do not submit the class demo unchanged.

## How to start and what to do

1. **Start.** Pick one repeated task. Write a small entry point specifying where role rules, verified information and exceptions live.
2. **Build.** Freeze the example and model settings you can control. Run with broad context and with your curated package.
3. **Check.** Compare source use, missing context and one output criterion. A tie or inconclusive result is acceptable.
4. **Package.** Submit both inputs and outputs, the index, exact source links or versions, and your recommendation.

Suggested pacing: first two days, lock the input and scope; middle of the week, make and check the artifact; final two days, revise, verify access and prepare evidence. Use the smallest case that can test the idea. If a tool is unavailable, label any substitute or simulation.

## Choose an implementation route

- **Creative:** Curate a brand kit and exercise one Figma-based or manual handoff.
- **Creative Engineer:** Test a Figma MCP handoff where access permits, with a documented alternative.
- **Engineering:** Build a small context manifest with source scope and missing-source behavior.

The evidence standard is identical. A design route can show a real supervised AI step separately from a clickable prototype; identify that boundary. A technical route still needs a reviewer-facing task, state, or outcome.

## What to submit

Use one document or repo landing page with named links in this order: **artifact**, **input and output**, **check or observation**, **decision/revision**, and **contribution note**. Include the versions or exact steps needed by an unfamiliar reviewer. Share privately if appropriate. Remove personal data, access tokens and unrelated chat history. Before you submit, open the links as a reviewer and verify that your claims correspond to something they can inspect.

## Core rubric · 80 points

| Criterion | Evidence for full credit | Points |
| --- | --- | ---: |
| Small entry and source index | Locate applicable instructions, trusted reference and an exception from a small index. | 20 |
| Comparable run setup | Use the same sample and document which settings and context differed. | 20 |
| Traceable observations | Link both actual outputs and compare source use or another declared criterion. | 20 |
| Defensible recommendation | Explain any limits and recommend which context should load when. | 20 |

For each row: **20** if the listed evidence is complete, usable and checkable; **15** if substantially met with a minor gap; **10** if partially met or hard to reproduce; **5** if there is a fragment or assertion with little usable evidence; **0** if absent or inaccessible. Completion cannot be inferred from polish.

## Relative quality · up to 20 points

**What stands out for this assignment:** The index helps retrieve the right evidence without making the task brittle.

Use the class comparison bands in the [grading guide](README.md) (5 / 10 / 15 / 20; zero if no evidence). Compare the quality and rationale of the work, not how much code, how many screens, or which tools were used.

## Before hand-in

- Can a person open and inspect the artifact without asking you for access?
- Is it clear what you did, what AI did, and what you verified?
- Have you separated actual behavior from simulations, aspirations and assumptions?
