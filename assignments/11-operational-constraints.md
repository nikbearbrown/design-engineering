# Week 11 assignment · Document an interpretable failure

[Chapter](../chapters/11-operational-constraints.md) · [Nina’s lecture slot](../lectures/week-11-copyright-awareness-and-asset-provenance-neu.html) · [Nik Bear’s worked lab](../labs/11-operational-constraints.md) · [Grading guide](README.md)

**When:** One week after the corresponding lab; Canvas confirms the actual deadline. **Points:** 100 points (80 requirements + up to 20 relative quality).

## What you are building and why

Make failures understandable: keep private data out of logs, preserve enough evidence to investigate, and explain what the system could not verify.

A useful failure record is inspectable without making private content public. Build one structured trace and one human explanation.

The Jung AI lab demonstrates the method. Use your own project or an instructor-approved variant for the assignment. Do not submit the worked demo unchanged.

## Start here

Gather these before you begin:

- A safe failure from Week 9 or 10
- A synthetic event or cleared input
- A place to store a redacted trace and a reviewer-facing status

**Scope for this assignment:** Choose one failure or uncertain state. Use only the fields necessary to reconstruct the event and review decision.

If you are stuck, return to the worked lab and reproduce its smallest step on a safe sample before expanding. If access blocks a tool, report the exact blocker, use the course-approved route, and label what is simulated or unverified.

## Choose your implementation route

- **Creative:** Review an oversharing risk and rewrite the user-facing status.
- **Creative Engineer:** Inspect a redacted trace and show how UI distinguishes blocked, failed and unknown.
- **Engineering:** Replay a safe failure fixture and explain the trace without exposing private data.

Use the same task and rubric whichever route you choose. Do not drop a required comparison or check because one route builds less code. A mock interface and a genuine AI run are different artifacts; label both.

## Assignment instructions

### Part 1. Minimal redacted trace (20 points)

1. Identify the event, intended reviewer and question they need answered. **(8 pts)**
2. List what must not enter the trace and who should be allowed to inspect it. **(8 pts)**
3. Specify the minimal fields for event, status, reason, source reference and version. **(4 pts)**

**Illustrative example, not a result to copy:** Keep case ID, status and version. Omit raw draft text and identities.

**Deliverable:** A short record/omit/access specification.

### Part 2. Clear state interpretation (20 points)

1. Run the safe case and capture a structured event as JSON, CSV or an equivalent exportable table. **(8 pts)**
2. Use a status that separates unknown, failed, blocked or successful where appropriate. Include an evidence reference. **(8 pts)**
3. Make a plain-language view from the same fields and give a next action instead of making a vague apology. **(4 pts)**

**Illustrative example, not a result to copy:** Unknown: not enough text to pick a lead. Next action: paste a fuller sample.

**Deliverable:** A redacted trace linked to the actual status shown.

### Part 3. Peer check and revision (20 points)

1. Ask a peer what occurred, what did not occur, and what they would do next. **(8 pts)**
2. Record their answer, then identify a misunderstood state or unnecessary disclosure. **(8 pts)**
3. Show one revision reflecting the observation. If no change is justified, articulate the remaining risk and next check. **(4 pts)**

**Illustrative example, not a result to copy:** Reader thought unknown meant negative. Reworded the status to “We couldn’t determine a lead.”

**Deliverable:** An observation record and a before/after or evidence-backed decision not to change.

### Part 4. Remaining risk and scope (20 points)

1. Name what the redacted trace can and cannot establish, and how a reviewer could look deeper if authorized. **(8 pts)**
2. Design or run one privacy or security check, such as ensuring raw input does not appear in a fixture export. **(8 pts)**
3. Link the failure result, trace, interpretation and next check through one reviewable path. **(4 pts)**

**Illustrative example, not a result to copy:** Search exported sample for the original copy; should find case ID only, not the text.

**Deliverable:** An audit note with evidence, limitations and follow-up.

## Copyable starting template

Use this to open a blank page. It is a starting structure, not a substitute for the four deliverables.

```text
Case ID and intended reviewer: ...
Record / omit / who can inspect: ...
Structure: status / reason / source reference: ...
Plain-language message and next action: ...
Peer interpretation / change / next check: ...
```

## Grading at a glance

| Part | Full-credit standard | Points |
| --- | --- | ---: |
| 1. Minimal redacted trace | Show a relevant event trace with sensitive content minimized or redacted. | 20 |
| 2. Clear state interpretation | Explain the real state and next action without inventing certainty. | 20 |
| 3. Peer check and revision | Record a peer’s interpretation and one change that addresses a gap. | 20 |
| 4. Remaining risk and scope | Specify which risk remains and how you would check it next. | 20 |
| **Core total** | All four parts above | **80** |

Each part shows its three scored checks (8 + 8 + 4). A complete, checkable item earns its listed points; useful but incomplete evidence earns partial credit. Missing, inaccessible, or unsupported evidence does not earn points for that item. Do not count visual polish as a substitute for evidence.

### Relative quality (up to 20 points)

**What stands out on this assignment:** A reader can reconstruct enough to act without being given private or irrelevant information.

Compare judgment, craft and usefulness of evidence within the same assignment, regardless of route. These are quality anchors, not quotas.

| Points | What this looks like on this assignment |
| ---: | --- |
| 20 | The reviewer can reconstruct enough to act without unnecessary disclosure. |
| 15 | Trace, explanation and revision line up with the evidence. |
| 10 | Relevant pieces exist but their relationship is difficult to verify. |
| 5 | The status obscures uncertainty or exposes more information than the reviewer needs. |
| 0 | There is not enough evidence to award quality points. |

## What not to do

- More logs do not necessarily improve observability.
- ‘Nothing happened’ is not the same as unknown.
- Do not claim a privacy or security check was run if it was not.

## Submission checklist

Submit one reviewable document or repo landing page through Canvas. Use the four parts above as headings. Link to artifacts and exact evidence beside the relevant part, rather than relying on a transcript. Open the links from a reviewer’s point of view before submitting. Public posting is not required.

- [ ] **Part 1:** A short record/omit/access specification.
- [ ] **Part 2:** A redacted trace linked to the actual status shown.
- [ ] **Part 3:** An observation record and a before/after or evidence-backed decision not to change.
- [ ] **Part 4:** An audit note with evidence, limitations and follow-up.

- [ ] Note what you did, what AI did, what you checked, and what remains uncertain.
- [ ] Remove private inputs, secrets and unrelated conversation history. Verify the instructor can open any retained links.

## Where this goes next

Use this redacted trace and human explanation as a proof pair in Week 12.
