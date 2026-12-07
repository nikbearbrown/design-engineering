# Week 8 assignment · Present and defend a working slice

[Chapter](../chapters/08-midterm-defense.md) · [Nina’s lecture slot](../lectures/week-08-art-direction-comparison-and-midterm-critique-neu.html) · [Nik Bear’s worked lab](../labs/08-midterm-defense.md) · [Grading guide](README.md)

**When:** One week after the corresponding lab; Canvas confirms the actual deadline. **Points:** 100 points (80 requirements + up to 20 relative quality).

## What you are building and why

Demonstrate a working slice and defend one consequential design choice with evidence you can open on request.

The midterm is a defense of a working slice, not an aspirational pitch. The reviewer should know what exists today and why you built it this way.

The Jung AI lab demonstrates the method. Use your own project or an instructor-approved variant for the assignment. Do not submit the worked demo unchanged.

## Start here

Gather these before you begin:

- Week 7 design source and bounded-run record
- One normal input and one safe boundary case
- A working review link or an offline fallback

**Scope for this assignment:** Prepare a three- to five-minute rehearsal unless Canvas specifies another length. Show one journey and one consequential decision, not the whole backlog.

If you are stuck, return to the worked lab and reproduce its smallest step on a safe sample before expanding. If access blocks a tool, report the exact blocker, use the course-approved route, and label what is simulated or unverified.

## Choose your implementation route

- **Creative:** Demo the journey and real assisted step.
- **Creative Engineer:** Demo behavior and the design-to-build connection.
- **Engineering:** Demo the runner, trace and user-visible outcome.

Use the same task and rubric whichever route you choose. Do not drop a required comparison or check because one route builds less code. A mock interface and a genuine AI run are different artifacts; label both.

## Assignment instructions

### Part 1. Working slice (20 points)

1. Name one audience and the task your current slice actually supports. State the task in your opening. **(8 pts)**
2. Record the exact input, start state and run instructions. Identify any mock or disconnected service. **(8 pts)**
3. Test the path as a reviewer with no prior setup. Prepare an honest fallback if access is likely to block review. **(4 pts)**

**Illustrative example, not a result to copy:** Enter a caption, see a cited phrase, decide whether to retain it. Batch analysis is outside scope.

**Deliverable:** The reviewed entry link, representative input and a short description of scope.

### Part 2. Reality and limits clear (20 points)

1. Show the normal result and one boundary case using the same product entry point. **(8 pts)**
2. Open the trace or excerpt from one actual bounded AI step. If it is recorded, identify the input, host and version. **(8 pts)**
3. State one limit that matters and distinguish live behavior from fixtures or future work. **(4 pts)**

**Illustrative example, not a result to copy:** Sparse input is shown in the fixture. The Madison excerpt separately shows the actual voice review.

**Deliverable:** Two visible paths plus one real-run excerpt or replay.

### Part 3. Independent rationale (20 points)

1. Prepare a decision receipt and one plausible rejected alternative. **(8 pts)**
2. Defend your choice without AI answering in the moment. Open the observation or source that supports it. **(8 pts)**
3. Name something concrete that could change your choice; distinguish evidence from taste. **(4 pts)**

**Illustrative example, not a result to copy:** I put the quote first because the reviewer missed it in the label-first layout. Returning editors may favor speed.

**Deliverable:** A rationale, an alternative and an inspectable evidence link.

### Part 4. Reviewer response and next action (20 points)

1. Capture one specific reviewer question or observation, including what they were looking at. **(8 pts)**
2. Choose a change or next check; name the result that would tell you it helped. **(8 pts)**
3. Submit the artifact, check, decision and response together so the reviewer can follow the sequence. **(4 pts)**

**Illustrative example, not a result to copy:** Reviewer could not tell a mock from live behavior. Add visible state labels and rerun the opening path.

**Deliverable:** A feedback response tied to one actionable follow-up.

## Copyable starting template

Use this to open a blank page. It is a starting structure, not a substitute for the four deliverables.

```text
Audience, one task and artifact link: ...
Normal / boundary demo inputs: ...
Actual AI run and limits: ...
Rejected alternative and why: ...
Reviewer question, my answer and next check: ...
```

## Grading at a glance

| Part | Full-credit standard | Points |
| --- | --- | ---: |
| 1. Working slice | Open the working slice and show the audience its critical task. | 20 |
| 2. Reality and limits clear | Demonstrate or replay the real AI step and label fixtures, limits and unfinished parts. | 20 |
| 3. Independent rationale | Defend one consequential choice and open relevant evidence without consulting AI for the answer. | 20 |
| 4. Reviewer response and next action | Record a reviewer question, your response and the next check. | 20 |
| **Core total** | All four parts above | **80** |

Each part shows its three scored checks (8 + 8 + 4). A complete, checkable item earns its listed points; useful but incomplete evidence earns partial credit. Missing, inaccessible, or unsupported evidence does not earn points for that item. Do not count visual polish as a substitute for evidence.

### Relative quality (up to 20 points)

**What stands out on this assignment:** The reviewer knows exactly what to trust and how to confirm it.

Compare judgment, craft and usefulness of evidence within the same assignment, regardless of route. These are quality anchors, not quotas.

| Points | What this looks like on this assignment |
| ---: | --- |
| 20 | A reviewer can see the behavior, inspect its limits and verify one consequential choice. |
| 15 | Credible demo and defense, with a minor evidence or follow-up gap. |
| 10 | Working behavior is visible but proof or reasoning is thin. |
| 5 | The audience must take key claims on trust. |
| 0 | There is not enough evidence to award quality points. |

## What not to do

- A future roadmap does not demonstrate current behavior.
- A list of tools is not a decision defense.
- Keep input and output visible in any fallback recording.

## Submission checklist

Submit one reviewable document or repo landing page through Canvas. Use the four parts above as headings. Link to artifacts and exact evidence beside the relevant part, rather than relying on a transcript. Open the links from a reviewer’s point of view before submitting. Public posting is not required.

- [ ] **Part 1:** The reviewed entry link, representative input and a short description of scope.
- [ ] **Part 2:** Two visible paths plus one real-run excerpt or replay.
- [ ] **Part 3:** A rationale, an alternative and an inspectable evidence link.
- [ ] **Part 4:** A feedback response tied to one actionable follow-up.

- [ ] Note what you did, what AI did, what you checked, and what remains uncertain.
- [ ] Remove private inputs, secrets and unrelated conversation history. Verify the instructor can open any retained links.

## Where this goes next

Use the weakest behavior surfaced in the defense to frame Week 9’s trust boundary.
