# Week 4 assignment · Design success and recovery

[Chapter](../chapters/04-interaction-design.md) · [Nina’s lecture slot](../lectures/week-04-visual-hierarchy-layout-and-interaction-cues-neu.html) · [Nik Bear’s worked lab](../labs/04-interaction-design.md) · [Grading guide](README.md)

**When:** One week after the corresponding lab; Canvas confirms the actual deadline. **Points:** 100 points (80 requirements + up to 20 relative quality).

## What you are building and why

Build a key interaction and a recovery path, then watch someone try both without coaching.

A useful design includes what happens when the ordinary path fails. The question is whether a first-time user can recover without you explaining how.

The Jung AI lab demonstrates the method. Use your own project or an instructor-approved variant for the assignment. Do not submit the worked demo unchanged.

## Start here

Gather these before you begin:

- Week 3 selected design and decision receipt
- One ordinary case and one safe failure case
- One peer or reviewer to attempt the task

**Scope for this assignment:** Build one ordinary path and one meaningful recovery path. You may prototype rather than implement production services, but clearly identify mocked states and real AI actions.

If you are stuck, return to the worked lab and reproduce its smallest step on a safe sample before expanding. If access blocks a tool, report the exact blocker, use the course-approved route, and label what is simulated or unverified.

## Choose your implementation route

- **Creative:** Build a clickable journey and observe a peer using it.
- **Creative Engineer:** Implement the critical path and run click checks plus a human walkthrough.
- **Engineering:** Build or simulate distinct service states and connect them to a reviewer-facing task path.

Use the same task and rubric whichever route you choose. Do not drop a required comparison or check because one route builds less code. A mock interface and a genuine AI run are different artifacts; label both.

## Assignment instructions

### Part 1. Normal path (20 points)

1. Write a one-sentence user goal and define how you will recognize successful completion. **(8 pts)**
2. Map the critical steps from the entry state to the visible result. Give the reviewer a clear start and finish. **(8 pts)**
3. Show the normal state with the exact sample input and expected action; label which behavior actually runs. **(4 pts)**

**Illustrative example, not a result to copy:** Paste a caption, inspect the cited evidence, then choose a sentence to revise.

**Deliverable:** A normal path with entry, action, result and completion state.

### Part 2. Recoverable failure (20 points)

1. Pick one plausible failure tied to the same task: sparse input, contradictory information, missing access or inability to complete a call. **(8 pts)**
2. Write the status in plain language. Explain what is known, what was not done, and one next action. **(8 pts)**
3. Make retry, recovery, or handoff reachable. Demonstrate how the user gets back to the task without guessing. **(4 pts)**

**Illustrative example, not a result to copy:** Not enough copy to identify a lead. Paste a fuller sample; no suggestion was approved.

**Deliverable:** The failure state, its trigger, and the actual recovery path.

### Part 3. Uncoached observation (20 points)

1. Give the participant a neutral goal with no explanation of the failure controls. **(8 pts)**
2. Record first action, whether they understood the status, and whether they found a next step. Ask them to explain it back after trying. **(8 pts)**
3. Keep direct observations separate from your interpretation and note any hints or prompts you gave. **(4 pts)**

**Illustrative example, not a result to copy:** Observed: they went back to the home screen. Inference: the recovery button looked disabled.

**Deliverable:** A short observation record and one specific problem to fix.

### Part 4. Evidence-driven revision (20 points)

1. Make one revision based on an observation, or give a reason backed by evidence for deferring it. **(8 pts)**
2. Show the changed state beside the prior version and repeat the relevant step if possible. **(8 pts)**
3. Provide a reviewer link or short walkthrough and flag any temporary simulation. **(4 pts)**

**Illustrative example, not a result to copy:** Changed “Try again” to “Paste a longer sample”; retest used the same short sentence.

**Deliverable:** Before/after evidence and a reproducible recovery check.

## Copyable starting template

Use this to open a blank page. It is a starting structure, not a substitute for the four deliverables.

```text
Task and completion condition: ...
Normal path: input → action → result: ...
Failure trigger → message → recovery → outcome: ...
Observed action vs. inferred cause: ...
Before/after and retest: ...
```

## Grading at a glance

| Part | Full-credit standard | Points |
| --- | --- | ---: |
| 1. Normal path | Show the critical ordinary action from entry to outcome. | 20 |
| 2. Recoverable failure | Show a plausible failure, accurate state wording and an actionable route forward. | 20 |
| 3. Uncoached observation | Save the uncoached task and observed behavior; separate it from inference. | 20 |
| 4. Evidence-driven revision | Point to the revised state and the observation that prompted it. | 20 |
| **Core total** | All four parts above | **80** |

Each part shows its three scored checks (8 + 8 + 4). A complete, checkable item earns its listed points; useful but incomplete evidence earns partial credit. Missing, inaccessible, or unsupported evidence does not earn points for that item. Do not count visual polish as a substitute for evidence.

### Relative quality (up to 20 points)

**What stands out on this assignment:** The recovery helps the user proceed without false certainty.

Compare judgment, craft and usefulness of evidence within the same assignment, regardless of route. These are quality anchors, not quotas.

| Points | What this looks like on this assignment |
| ---: | --- |
| 20 | People can understand the failure and recover without hints; the revision directly addresses observed behavior. |
| 15 | The normal and failure cases are clear, and the evidence supports a useful change. |
| 10 | The recovery is present, but the observation or retest is too limited to support a strong claim. |
| 5 | The error is visible but the next action or result remains ambiguous. |
| 0 | There is not enough evidence to award quality points. |

## What not to do

- A disabled control is not a recovery path.
- Do not blame the participant for missing a label.
- A service error, a refusal, and insufficient evidence are different even if the UI uses a common pattern.

## Submission checklist

Submit one reviewable document or repo landing page through Canvas. Use the four parts above as headings. Link to artifacts and exact evidence beside the relevant part, rather than relying on a transcript. Open the links from a reviewer’s point of view before submitting. Public posting is not required.

- [ ] **Part 1:** A normal path with entry, action, result and completion state.
- [ ] **Part 2:** The failure state, its trigger, and the actual recovery path.
- [ ] **Part 3:** A short observation record and one specific problem to fix.
- [ ] **Part 4:** Before/after evidence and a reproducible recovery check.

- [ ] Note what you did, what AI did, what you checked, and what remains uncertain.
- [ ] Remove private inputs, secrets and unrelated conversation history. Verify the instructor can open any retained links.

## Where this goes next

Week 5 turns one repeated state from this flow into a reusable component or rule.
