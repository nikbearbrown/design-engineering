# Week 1 assignment · Build the smallest useful handoff

[Chapter](../chapters/01-creative-engineer.md) · [Nina’s lecture slot](../lectures/week-01-audience-positioning-and-outcomes-neu.html) · [Nik Bear’s worked lab](../labs/01-creative-engineer.md) · [Grading guide](README.md)

**When:** One week after the corresponding lab; Canvas confirms the actual deadline. **Points:** 100 points (80 requirements + up to 20 relative quality).

## What you are building and why

Turn a useful capability into something people can try, and show where human and AI work meet.

Most handoffs fail at the point where the next person cannot tell what to do. You are building the smallest slice that fixes that problem, not a whole app.

The Jung AI lab demonstrates the method. Use your own project or an instructor-approved variant for the assignment. Do not submit the worked demo unchanged.

## Start here

Gather these before you begin:

- Your Chapter 0 result, a public example, or your own cleared project material
- A single representative output: a card, API response, spreadsheet row, or AI answer
- A simple prototyping tool or editor

**Scope for this assignment:** Pick one audience and one two-minute task. The result may demonstrate approved no-code or working code. If it is a mock, label it; a peer should still be able to attempt the task.

If you are stuck, return to the worked lab and reproduce its smallest step on a safe sample before expanding. If access blocks a tool, report the exact blocker, use the course-approved route, and label what is simulated or unverified.

## Choose your implementation route

- **Creative:** Sketch the missing interface or communication.
- **Creative Engineer:** Wire a small interface to representative data.
- **Engineering:** Draw the service behavior and expose one end-user state.

Use the same task and rubric whichever route you choose. Do not drop a required comparison or check because one route builds less code. A mock interface and a genuine AI run are different artifacts; label both.

## Assignment instructions

### Part 1. Audience and action (20 points)

1. Name one person by role and say when they encounter this artifact. **(8 pts)**
2. Write a single observable task, including what completion looks like. **(8 pts)**
3. Save a before capture that shows the current output without describing in advance what is wrong. **(4 pts)**

**Illustrative example, not a result to copy:** Brand editor opens an analysis result. Done means locating the cited phrase and identifying one next edit.

**Deliverable:** One role, one testable task, and the initial artifact.

### Part 2. Before/after handoff (20 points)

1. Identify one missing handoff: action, context, status, or evidence. Work on that issue only. **(8 pts)**
2. Draw or build an after-state with a next action and one piece of evidence the user can inspect. **(8 pts)**
3. Show the transition from before to after at comparable scale and label what actually works versus what is simulated. **(4 pts)**

**Illustrative example, not a result to copy:** Before: Sage / 0.81. After: See the source phrase → decide which sentence to edit.

**Deliverable:** Matched before/after views and a short interaction path.

### Part 3. Peer or first-step check (20 points)

1. Give one peer the written task without explaining which control to use, or run a reproducible first-step check where applicable. **(8 pts)**
2. Record the first action, whether the task completed, and where the participant hesitated or stopped. Do not infer motives. **(8 pts)**
3. If the relevant part is still confusing, change one element and list a specific retest. **(4 pts)**

**Illustrative example, not a result to copy:** Observed: clicked the label, not the quote. Interpretation: the quote may not look actionable.

**Deliverable:** Task card, check result and one plausible follow-up.

### Part 4. Contribution and revision record (20 points)

1. Label what you changed yourself and what AI contributed. **(8 pts)**
2. Open from the reviewer’s entry point and confirm the path or annotations work. **(8 pts)**
3. Put your rationale and the result next to the artifact instead of hiding them in a separate transcript. **(4 pts)**

**Illustrative example, not a result to copy:** I chose the label; Madison drafted alternatives; the peer’s first click prompted the revision.

**Deliverable:** A single entry point to both views, the check, and your decision.

## Copyable starting template

Use this to open a blank page. It is a starting structure, not a substitute for the four deliverables.

```text
Audience and observable task: ...
Before artifact: ...
After artifact and usable next action: ...
Check: expected / observed / limitation: ...
Who made the change and why: ...
```

## Grading at a glance

| Part | Full-credit standard | Points |
| --- | --- | ---: |
| 1. Audience and action | Name one intended audience, their task and first visible action. | 20 |
| 2. Before/after handoff | Use comparable before and after states that make the handoff inspectable. | 20 |
| 3. Peer or first-step check | Record a repeatable first-step test or what a peer actually did. | 20 |
| 4. Contribution and revision record | Identify human/AI work and show the resulting change or a justified deferral. | 20 |
| **Core total** | All four parts above | **80** |

Each part shows its three scored checks (8 + 8 + 4). A complete, checkable item earns its listed points; useful but incomplete evidence earns partial credit. Missing, inaccessible, or unsupported evidence does not earn points for that item. Do not count visual polish as a substitute for evidence.

### Relative quality (up to 20 points)

**What stands out on this assignment:** The new handoff genuinely helps the audience act.

Compare judgment, craft and usefulness of evidence within the same assignment, regardless of route. These are quality anchors, not quotas.

| Points | What this looks like on this assignment |
| ---: | --- |
| 20 | The new handoff measurably or visibly helps the person take the intended next step. |
| 15 | A clear handoff with a valid check and a defensible revision. |
| 10 | A usable draft whose evidence does not yet establish much improvement. |
| 5 | The visual changes are clear but the user’s next action is still mostly assumed. |
| 0 | There is not enough evidence to award quality points. |

## What not to do

- Adding pages instead of repairing the handoff hides the actual problem.
- A nice screenshot does not show what happens after the first click.

## Submission checklist

Submit one reviewable document or repo landing page through Canvas. Use the four parts above as headings. Link to artifacts and exact evidence beside the relevant part, rather than relying on a transcript. Open the links from a reviewer’s point of view before submitting. Public posting is not required.

- [ ] **Part 1:** One role, one testable task, and the initial artifact.
- [ ] **Part 2:** Matched before/after views and a short interaction path.
- [ ] **Part 3:** Task card, check result and one plausible follow-up.
- [ ] **Part 4:** A single entry point to both views, the check, and your decision.

- [ ] Note what you did, what AI did, what you checked, and what remains uncertain.
- [ ] Remove private inputs, secrets and unrelated conversation history. Verify the instructor can open any retained links.

## Where this goes next

Bring the audience and observed friction into Week 2. They may change which problem you choose.
