# Week 9 assignment · Design an approval and recovery boundary

[Chapter](../chapters/09-trust-human-intervention.md) · [Nina’s lecture slot](../lectures/week-09-designing-for-trust-without-borrowing-it-neu.html) · [Nik Bear’s worked lab](../labs/09-trust-human-intervention.md) · [Grading guide](README.md)

**When:** One week after the corresponding lab; Canvas confirms the actual deadline. **Points:** 100 points (80 requirements + up to 20 relative quality).

## What you are building and why

Design what happens when an agent must stop, ask permission, or hand off, and show what the reviewer needs to make a decision.

Approval is consequential. A person must see what will happen, inspect why, and be able to decline or recover.

The Jung AI lab demonstrates the method. Use your own project or an instructor-approved variant for the assignment. Do not submit the worked demo unchanged.

## Start here

Gather these before you begin:

- Week 7 workflow or Week 8 boundary case
- Two safe inputs with contrasting outcomes
- Prototype, code entry point or inspectable state diagram

**Scope for this assignment:** Keep actions within a safe classroom environment. Use a mock for any external or irreversible action and do not publish or send anything.

If you are stuck, return to the worked lab and reproduce its smallest step on a safe sample before expanding. If access blocks a tool, report the exact blocker, use the course-approved route, and label what is simulated or unverified.

## Choose your implementation route

- **Creative:** Design the approval and recovery states and walk through them.
- **Creative Engineer:** Implement a confirmation and recovery path.
- **Engineering:** Enforce permission and handoff in a fixture run; expose the result to the user.

Use the same task and rubric whichever route you choose. Do not drop a required comparison or check because one route builds less code. A mock interface and a genuine AI run are different artifacts; label both.

## Assignment instructions

### Part 1. Scope and owner (20 points)

1. Inventory which actions are automatic, which need a named reviewer, and which are prohibited. **(8 pts)**
2. For the approval step, specify actor, scope, effect and what happens without a decision. **(8 pts)**
3. Write a stop or handoff rule for unclear evidence, missing permission, or timeout. **(4 pts)**

**Illustrative example, not a result to copy:** AI may draft. Editor may approve an internal preview only. Neither publishes externally.

**Deliverable:** A permission table and one explicit stop rule.

### Part 2. Two contrasting outcomes (20 points)

1. Design an approval view or state transition that shows the proposed action and underlying evidence together. **(8 pts)**
2. Make approve, decline or request revision distinguishable. Describe what each changes. **(8 pts)**
3. Give the reviewer a direct path to the original evidence so they do not have to trust the summary. **(4 pts)**

**Illustrative example, not a result to copy:** “Approve for internal review only” appears beside the source quote and a Return for revision option.

**Deliverable:** Approval and recovery states with inspectable support.

### Part 3. Evidence visible to reviewer (20 points)

1. Run the allowed case and a blocked, uncertain or rejected case from the same entry point. **(8 pts)**
2. Record input, expected behavior, actual side effects and what did not happen. **(8 pts)**
3. Verify that a rejected or timed-out case did not advance. Label any simulated side effects. **(4 pts)**

**Illustrative example, not a result to copy:** The supported draft can move to review; the planted quote fails the check and no approval is recorded.

**Deliverable:** Records for two opposing outcomes and a check on downstream behavior.

### Part 4. Decision and recovery record (20 points)

1. Create a receipt giving outcome, owner, date, scope and evidence. **(8 pts)**
2. Explain how a disagreement or changed source prompts a new review rather than silently reusing approval. **(8 pts)**
3. Provide instructions a fresh reviewer can follow to reproduce your decision. **(4 pts)**

**Illustrative example, not a result to copy:** Declined at source check. Send back for correction and require a fresh sign-off.

**Deliverable:** A decision receipt and reproducible recovery path.

## Copyable starting template

Use this to open a blank page. It is a starting structure, not a substitute for the four deliverables.

```text
Proposed action / owner / scope: ...
Evidence the reviewer sees: ...
Allowed case → actual result: ...
Blocked case → actual result and what did not happen: ...
Receipt / recovery / next approval condition: ...
```

## Grading at a glance

| Part | Full-credit standard | Points |
| --- | --- | ---: |
| 1. Scope and owner | State who may approve what, in what scope, and which actions remain prohibited. | 20 |
| 2. Two contrasting outcomes | Demonstrate one permitted and one stopped, unknown or recovery outcome. | 20 |
| 3. Evidence visible to reviewer | Show the underlying evidence before the approval control. | 20 |
| 4. Decision and recovery record | Record the decision, whether any action occurred, and the route for decline or revision. | 20 |
| **Core total** | All four parts above | **80** |

Each part shows its three scored checks (8 + 8 + 4). A complete, checkable item earns its listed points; useful but incomplete evidence earns partial credit. Missing, inaccessible, or unsupported evidence does not earn points for that item. Do not count visual polish as a substitute for evidence.

### Relative quality (up to 20 points)

**What stands out on this assignment:** A person can make an informed, bounded decision rather than clicking approval blindly.

Compare judgment, craft and usefulness of evidence within the same assignment, regardless of route. These are quality anchors, not quotas.

| Points | What this looks like on this assignment |
| ---: | --- |
| 20 | A genuinely informed decision and proof the workflow honors refusal. |
| 15 | Clear roles, evidence and contrasting outcomes. |
| 10 | A useful gate with an underdeveloped stop or recovery. |
| 5 | A control asks for approval without enough context to decide. |
| 0 | There is not enough evidence to award quality points. |

## What not to do

- A generic Approve control does not define consent.
- A mock action is not an executed action.
- Silence never counts as approval.

## Submission checklist

Submit one reviewable document or repo landing page through Canvas. Use the four parts above as headings. Link to artifacts and exact evidence beside the relevant part, rather than relying on a transcript. Open the links from a reviewer’s point of view before submitting. Public posting is not required.

- [ ] **Part 1:** A permission table and one explicit stop rule.
- [ ] **Part 2:** Approval and recovery states with inspectable support.
- [ ] **Part 3:** Records for two opposing outcomes and a check on downstream behavior.
- [ ] **Part 4:** A decision receipt and reproducible recovery path.

- [ ] Note what you did, what AI did, what you checked, and what remains uncertain.
- [ ] Remove private inputs, secrets and unrelated conversation history. Verify the instructor can open any retained links.

## Where this goes next

Week 10 makes one condition from this boundary into a test that can disagree.
