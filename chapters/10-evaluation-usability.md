# 10 · Test what can fail

[Previous](09-trust-human-intervention.md) · [All chapters](README.md) · [Next](11-operational-constraints.md)

**TL;DR:** Write an automated check and a human usability test that can both fail, then use the results to decide what to revise.

## Nina: Design for Non-Designers

**Test what could prove you wrong**

Give a peer a real task and stay silent. Compare an observation such as “clicked Student accounts twice” with an inference such as “did not understand eligibility.”

## Nik Bear: Madison AI Lab

**Live demo, not slides.** Start with `Madison check-claims`.

Ask Madison to turn a claim into a test card. Use the included simple checker with a good and bad fixture, then run a human task on the interface. Show which test fails and which question only a person can answer.

- From the course repo root: `python3 chapters/source/examples/chapter-10/checkers.py --weak` (expect one assertion failure), then `python3 chapters/source/examples/chapter-10/checkers.py` (expect all checks to pass). See the [test card](source/examples/chapter-10/test-card.md).

## Student Lab Assignment

Write and run one deterministic and one human qualitative test. Demonstrate a contrasting case that can make a test fail.

[Open the full assignment and rubric](../assignments/10-evaluation-usability.md).

## Supporting reading

[Copied book chapter](source/10-evaluation-usability.md). The course lab and assignment take precedence over any old submission instructions in the reading.
