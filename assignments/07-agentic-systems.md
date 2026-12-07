# Week 7 assignment · Conduct a bounded AI loop

[Chapter](../chapters/07-agentic-systems.md) · [Nina’s lecture slot](../lectures/week-07-consistency-across-channels-neu.html) · [Nik Bear’s worked lab](../labs/07-agentic-systems.md) · [Grading guide](README.md)

**When:** One week after the corresponding lab; Canvas confirms the actual deadline. **Points:** 100 points (80 requirements + up to 20 relative quality).

## What you are building and why

Run one bounded AI workflow and show where a person inspects the output, makes a decision, or stops the work.

This week you are conducting one bounded loop, not asking an agent to finish an entire feature. A human checkpoint should be explicit and capable of changing what happens next.

The Jung AI lab demonstrates the method. Use your own project or an instructor-approved variant for the assignment. Do not submit the worked demo unchanged.

## Start here

Gather these before you begin:

- Your Week 6 context index or an equivalent bounded brief
- One safe sample input and one plausible error or ambiguity
- An approved AI host and a small place to record trace and decision

**Scope for this assignment:** One actual AI step, one explicit checkpoint before a consequential action, and one observed or planted contrast. No external posting, irreversible actions, or private records are needed.

If you are stuck, return to the worked lab and reproduce its smallest step on a safe sample before expanding. If access blocks a tool, report the exact blocker, use the course-approved route, and label what is simulated or unverified.

## Choose your implementation route

- **Creative:** Run an AI-assisted copy or critique step inside an approved workflow.
- **Creative Engineer:** Connect one bounded AI step to a prototype with a review state.
- **Engineering:** Run an agent against fixtures with an explicit tool allowlist and stop rule.

Use the same task and rubric whichever route you choose. Do not drop a required comparison or check because one route builds less code. A mock interface and a genuine AI run are different artifacts; label both.

## Assignment instructions

### Part 1. Bounded contract (20 points)

1. Write a short contract naming the goal, inputs, permitted outputs or tools, prohibited actions, and stop condition. **(8 pts)**
2. Draw the sequence: observe, draft, inspect, then accept, revise or stop. Mark who owns each step. **(8 pts)**
3. Name one condition that sends the workflow back to the human rather than retrying automatically. **(4 pts)**

**Illustrative example, not a result to copy:** Output is a draft voice note only. Do not post. Stop if cited wording does not occur in the input.

**Deliverable:** A one-page bounded workflow with explicit responsibilities.

### Part 2. Actual step and trace (20 points)

1. Run the selected AI step with the approved input package and capture the input version, relevant result and host. **(8 pts)**
2. Record outputs as they occurred. If you add a deliberate bad case, label it as planted rather than attributing it to the model. **(8 pts)**
3. Record the case ID or link so someone can reproduce the critical part without access to the whole transcript. **(4 pts)**

**Illustrative example, not a result to copy:** run-01: critique of sample-A; run-02: planted unsupported claim used to check the gate.

**Deliverable:** A redacted run record with actual and fixture outputs clearly distinguished.

### Part 3. Human checkpoint (20 points)

1. Before advancing, inspect one quote, factual assertion, behavior or other meaningful condition against evidence. **(8 pts)**
2. Record who checked, what source or result they looked at, and their disposition: accept, revise, refuse or escalate. **(8 pts)**
3. Show the same checkpoint receiving a plausible bad or ambiguous input. State why the response differs. **(4 pts)**

**Illustrative example, not a result to copy:** Quote absent from source. Human disposition: reject draft; do not send it to the next step.

**Deliverable:** A human checkpoint receipt with the actual check and the contrast.

### Part 4. Next action justified by evidence (20 points)

1. Show the changed next input, revised draft, or explicit decision to stop; do not end the record at a vague approval. **(8 pts)**
2. Identify what the process still relies on a person to notice, and what can be checked automatically next time. **(8 pts)**
3. Assemble the brief, diagram, redacted record and decision into one reviewable entry point. **(4 pts)**

**Illustrative example, not a result to copy:** Next prompt requires literal source spans; exact presence can be checked automatically, meaning remains human review.

**Deliverable:** A trace from initial input to the chosen next action or recorded stop.

## Copyable starting template

Use this to open a blank page. It is a starting structure, not a substitute for the four deliverables.

```text
Goal, tools allowed, and stop rule: ...
Actual run ID, inputs, and output extract: ...
Human checkpoint: who / evidence / disposition: ...
Contrasting case (actual or planted): ...
Next input or recorded stop: ...
```

## Grading at a glance

| Part | Full-credit standard | Points |
| --- | --- | ---: |
| 1. Bounded contract | Document permitted inputs, outputs, owner and a stop condition. | 20 |
| 2. Actual step and trace | Record a real bounded step with redacted input and output. | 20 |
| 3. Human checkpoint | Show the point where a human inspected the evidence and made a decision. | 20 |
| 4. Next action justified by evidence | Show how that decision changed or stopped the next action. | 20 |
| **Core total** | All four parts above | **80** |

Each part shows its three scored checks (8 + 8 + 4). A complete, checkable item earns its listed points; useful but incomplete evidence earns partial credit. Missing, inaccessible, or unsupported evidence does not earn points for that item. Do not count visual polish as a substitute for evidence.

### Relative quality (up to 20 points)

**What stands out on this assignment:** The checkpoint prevents or corrects a meaningful issue instead of merely acknowledging it.

Compare judgment, craft and usefulness of evidence within the same assignment, regardless of route. These are quality anchors, not quotas.

| Points | What this looks like on this assignment |
| ---: | --- |
| 20 | The checkpoint prevents or corrects a meaningful issue, and the next action follows visibly from the decision. |
| 15 | The real run and contrast show why the human check matters. |
| 10 | A complete loop with a weak contrast or a lightly justified human choice. |
| 5 | The workflow records outputs but the human decision does not meaningfully affect what happens. |
| 0 | There is not enough evidence to award quality points. |

## What not to do

- A generic approval button is not a human checkpoint.
- Do not show simulated outputs as execution.
- A long transcript is not evidence of an intelligent sequence.

## Submission checklist

Submit one reviewable document or repo landing page through Canvas. Use the four parts above as headings. Link to artifacts and exact evidence beside the relevant part, rather than relying on a transcript. Open the links from a reviewer’s point of view before submitting. Public posting is not required.

- [ ] **Part 1:** A one-page bounded workflow with explicit responsibilities.
- [ ] **Part 2:** A redacted run record with actual and fixture outputs clearly distinguished.
- [ ] **Part 3:** A human checkpoint receipt with the actual check and the contrast.
- [ ] **Part 4:** A trace from initial input to the chosen next action or recorded stop.

- [ ] Note what you did, what AI did, what you checked, and what remains uncertain.
- [ ] Remove private inputs, secrets and unrelated conversation history. Verify the instructor can open any retained links.

## Where this goes next

Bring this loop, one run and one consequential choice into the Week 8 midterm defense.
