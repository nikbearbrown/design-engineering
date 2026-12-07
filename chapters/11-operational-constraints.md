# 11 · Privacy, security, observability and interpretability

[Previous](10-evaluation-usability.md) · [All chapters](README.md) · [Next](12-delivery-professional-evidence.md)

**TL;DR:** Make failures understandable: keep private data out of logs, preserve enough evidence to investigate, and explain what the system could not verify.

## Nina: Design for Non-Designers

**Make a failure interpretable**

Show two messages: “Something went wrong” and “We couldn’t verify eligibility.” Ask what each person would do next. Discuss what should stay out of logs.

## Nik Bear: Madison AI Lab

**Live demo, not slides.** Start with `Madison write-a-results-report`.

Use a safe missing-source fixture to produce a redacted trace. Ask Madison to summarize it, verify every sentence against the trace, and revise language that confuses “unknown” with “nothing happened.” Show the before/after status and retained evidence.



## Student Lab Assignment

Revise your experience after an observed problem. Add one safe trace and a human-readable explanation.

[Open the full assignment and rubric](../assignments/11-operational-constraints.md).

## Supporting reading

[Copied book chapter](source/11-operational-constraints.md). The course lab and assignment take precedence over any old submission instructions in the reading.
