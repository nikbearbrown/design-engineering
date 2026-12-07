# Week 10 assignment · Write tests that can fail

[Chapter](../chapters/10-evaluation-usability.md) · [Nina’s lecture slot](../lectures/week-10-accessible-design-and-human-usability-checks-neu.html) · [Nik Bear’s worked lab](../labs/10-evaluation-usability.md) · [Grading guide](README.md)

**When:** One week after the corresponding lab; Canvas confirms the actual deadline. **Points:** 100 points (80 requirements + up to 20 relative quality).

## What you are building and why

Write an automated check and a human usability test that can both fail, then use the results to decide what to revise.

A test can disagree with you. Separate what a machine can verify from the judgment a person needs to make.

The Jung AI lab demonstrates the method. Use your own project or an instructor-approved variant for the assignment. Do not submit the worked demo unchanged.

## Start here

Gather these before you begin:

- One consequential claim
- A safe positive fixture and a deliberate negative or contrast
- A deterministic check and an approved human reviewer

**Scope for this assignment:** Test small, safe, local behavior. Do not let a tool-generated check stand until you have inspected it and tried a plausible negative.

If you are stuck, return to the worked lab and reproduce its smallest step on a safe sample before expanding. If access blocks a tool, report the exact blocker, use the course-approved route, and label what is simulated or unverified.

## Choose your implementation route

- **Creative:** Use a scripted check for a measurable property and run a peer usability task.
- **Creative Engineer:** Use an automated behavior check plus peer observation.
- **Engineering:** Test success and refusal/unknown fixtures and check whether a reviewer understands the output.

Use the same task and rubric whichever route you choose. Do not drop a required comparison or check because one route builds less code. A mock interface and a genuine AI run are different artifacts; label both.

## Assignment instructions

### Part 1. Falsifiable criteria (20 points)

1. Write the exact claim and its pass/fail condition before you run it. **(8 pts)**
2. Write a separate qualitative task with an observable criterion. Do not tell the reviewer the answer you hope to see. **(8 pts)**
3. Explain what a script checks and what requires human judgment, and link the original evidence. **(4 pts)**

**Illustrative example, not a result to copy:** Script: does the exact quote occur? Human: does it actually justify the proposed interpretation?

**Deliverable:** Two test cards with setup, checker, and failure condition.

### Part 2. Contrasting cases and results (20 points)

1. Create an expected-good fixture and one plausible case that should fail for the reason you named. **(8 pts)**
2. Run the deterministic check and preserve exact instructions, inputs and outcomes. Label deliberately planted errors. **(8 pts)**
3. Confirm that failure is not a setup error. If both cases pass, inspect what the check actually measures before revising it. **(4 pts)**

**Illustrative example, not a result to copy:** Quote is absent from an otherwise valid record: the check must fail for quote absence, not invalid format.

**Deliverable:** Both fixtures, run steps, and positive and negative results.

### Part 3. Separate human check (20 points)

1. Give a person the same task you wrote, without hints about the correct result. **(8 pts)**
2. Record behavior or words apart from your inference. Distinguish an actual person from a simulated evaluator. **(8 pts)**
3. If automated and qualitative results differ, explain why they can both be accurate. **(4 pts)**

**Illustrative example, not a result to copy:** Script found the source line. A reader still judged the line irrelevant to the tone claim.

**Deliverable:** A redacted observation and what it does or does not establish.

### Part 4. Evidence-linked revision (20 points)

1. Revise an artifact or defend keeping it unchanged using one test result. **(8 pts)**
2. If feasible, rerun on a new or comparable case; distinguish whether the result was replicated or only observed once. **(8 pts)**
3. Organize the decisive evidence so a second reviewer can reproduce it and see the remaining uncertainty. **(4 pts)**

**Illustrative example, not a result to copy:** Moved the evidence cue and checked a fresh reviewer could locate it; this is not classifier validation.

**Deliverable:** A decision, linked tests and an explicit limitation.

## Copyable starting template

Use this to open a blank page. It is a starting structure, not a substitute for the four deliverables.

```text
Claim and declared failure condition: ...
Expected pass / expected fail: ...
Exact steps and actual results: ...
Human task / observation / interpretation: ...
What changed and what remains untested: ...
```

## Grading at a glance

| Part | Full-credit standard | Points |
| --- | --- | ---: |
| 1. Falsifiable criteria | State both claims, who checks them and what would count as failure before running. | 20 |
| 2. Contrasting cases and results | Provide positive/negative fixtures, the check and the observed results. | 20 |
| 3. Separate human check | Run a qualitative task and separate observation from inference. | 20 |
| 4. Evidence-linked revision | Link the test results to a revision or a justified decision to keep the design. | 20 |
| **Core total** | All four parts above | **80** |

Each part shows its three scored checks (8 + 8 + 4). A complete, checkable item earns its listed points; useful but incomplete evidence earns partial credit. Missing, inaccessible, or unsupported evidence does not earn points for that item. Do not count visual polish as a substitute for evidence.

### Relative quality (up to 20 points)

**What stands out on this assignment:** The checks can invalidate the claim and distinguish machine-verifiable facts from human judgment.

Compare judgment, craft and usefulness of evidence within the same assignment, regardless of route. These are quality anchors, not quotas.

| Points | What this looks like on this assignment |
| ---: | --- |
| 20 | Evidence could change your mind, and makes the boundary between machine checks and human judgment visible. |
| 15 | Contrasts discriminate between cases and inform a clear decision. |
| 10 | Tests run but do not fully challenge the claim or explain the human result. |
| 5 | Checks merely confirm an output exists or confuse synthetic and observed evidence. |
| 0 | There is not enough evidence to award quality points. |

## What not to do

- A check that cannot fail is not a test of that claim.
- Quote presence is not source support.
- An AI persona is not a human usability participant.

## Submission checklist

Submit one reviewable document or repo landing page through Canvas. Use the four parts above as headings. Link to artifacts and exact evidence beside the relevant part, rather than relying on a transcript. Open the links from a reviewer’s point of view before submitting. Public posting is not required.

- [ ] **Part 1:** Two test cards with setup, checker, and failure condition.
- [ ] **Part 2:** Both fixtures, run steps, and positive and negative results.
- [ ] **Part 3:** A redacted observation and what it does or does not establish.
- [ ] **Part 4:** A decision, linked tests and an explicit limitation.

- [ ] Note what you did, what AI did, what you checked, and what remains uncertain.
- [ ] Remove private inputs, secrets and unrelated conversation history. Verify the instructor can open any retained links.

## Where this goes next

Keep the test cards for the Week 11 audit and the Week 12 portfolio proof path.
