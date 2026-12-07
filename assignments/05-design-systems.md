# Week 5 assignment · Make a small, inspectable design system

[Chapter](../chapters/05-design-systems.md) · [Nina’s lecture slot](../lectures/week-05-color-typography-and-a-reusable-identity-neu.html) · [Nik Bear’s worked lab](../labs/05-design-systems.md) · [Grading guide](README.md)

**When:** One week after the corresponding lab; Canvas confirms the actual deadline. **Points:** 100 points (80 requirements + up to 20 relative quality).

## What you are building and why

Use reusable components and shared rules to keep a design consistent, and make changes easy for people and agents to inspect.

A design system should prevent meaningful inconsistencies and make changes explainable. It is not merely a mood board or a collection of polished screenshots.

The Jung AI lab demonstrates the method. Use your own project or an instructor-approved variant for the assignment. Do not submit the worked demo unchanged.

## Start here

Gather these before you begin:

- Week 4’s journey and states
- Two places that repeat a component or meaning
- An editable design file, code workspace, or approved structured equivalent

**Scope for this assignment:** Model one repeated component or status family and reuse it in two real instances. Keep the work small and show one meaningful revision. You do not need a full brand manual.

If you are stuck, return to the worked lab and reproduce its smallest step on a safe sample before expanding. If access blocks a tool, report the exact blocker, use the course-approved route, and label what is simulated or unverified.

## Choose your implementation route

- **Creative:** Make named components, visual rules and a before/after.
- **Creative Engineer:** Map Figma components or design tokens to implementation.
- **Engineering:** Define versioned states and write one trace a human can read.

Use the same task and rubric whichever route you choose. Do not drop a required comparison or check because one route builds less code. A mock interface and a genuine AI run are different artifacts; label both.

## Assignment instructions

### Part 1. Reusable source (20 points)

1. Identify two instances where a repeated element drifts or risks drifting in meaning, wording or layout. **(8 pts)**
2. Create a named component or structured specification with one stable rule and explicit variants. **(8 pts)**
3. Link the editable source, name the reviewer entry point, and include a short rule in plain language. **(4 pts)**

**Illustrative example, not a result to copy:** Status banner / Unknown: title names the limitation, description gives the next action, action remains enabled.

**Deliverable:** Editable component or schema plus a short specification.

### Part 2. Meaning and accessibility (20 points)

1. Explain the meaning of each relevant state and use a label or icon in addition to color. **(8 pts)**
2. Check one relevant visual or interaction requirement, such as contrast, hierarchy at a narrow viewport, or a keyboard path. Record how you checked. **(8 pts)**
3. Show a counterexample that violates the rule and explain why it would confuse a person. **(4 pts)**

**Illustrative example, not a result to copy:** Two red dots can mean mixed or blocked; the revised system spells out Mixed voice and Review blocked.

**Deliverable:** A state table with cues and one accessibility or legibility check.

### Part 3. Two consistent instances (20 points)

1. Apply the shared rule to two concrete screens, results or components. **(8 pts)**
2. Change one value or rule in the source, then show what changed in both instances. If variants are synchronized manually, label that. **(8 pts)**
3. Record what did not propagate or what needed human approval rather than implying automatic behavior. **(4 pts)**

**Illustrative example, not a result to copy:** Added “not enough evidence” to both the result banner and review list; an export screenshot remained unchanged until rebuilt.

**Deliverable:** Before/after evidence from two instances and the propagation method.

### Part 4. Versioned change and explanation (20 points)

1. Record the version, reason, owner and source location for the change. **(8 pts)**
2. Write a machine-readable row or object describing component, variant, action and evidence, then a brief human-readable summary. **(8 pts)**
3. Ask a reviewer to trace the final instance back to the rule, or record exact inspection steps if unavailable. **(4 pts)**

**Illustrative example, not a result to copy:** status=unknown; rule=status-banner-v2; reason=insufficient evidence; source=component file; owner=student.

**Deliverable:** A versioned change receipt and a reviewer path linking rule to instance.

## Copyable starting template

Use this to open a blank page. It is a starting structure, not a substitute for the four deliverables.

```text
Component name and rule: ...
Variant → meaning → non-color cue: ...
Instance 1 / instance 2: ...
Check and counterexample: ...
Version / owner / what changed / evidence: ...
```

## Grading at a glance

| Part | Full-credit standard | Points |
| --- | --- | ---: |
| 1. Reusable source | Provide editable or inspectable component source plus its use rules. | 20 |
| 2. Meaning and accessibility | Name the state and show a non-color cue and legible hierarchy. | 20 |
| 3. Two consistent instances | Show the same rule applied to two visible instances. | 20 |
| 4. Versioned change and explanation | Record what changed, what did not, and where a reviewer can inspect the source. | 20 |
| **Core total** | All four parts above | **80** |

Each part shows its three scored checks (8 + 8 + 4). A complete, checkable item earns its listed points; useful but incomplete evidence earns partial credit. Missing, inaccessible, or unsupported evidence does not earn points for that item. Do not count visual polish as a substitute for evidence.

### Relative quality (up to 20 points)

**What stands out on this assignment:** The system makes a consequential inconsistency harder to introduce.

Compare judgment, craft and usefulness of evidence within the same assignment, regardless of route. These are quality anchors, not quotas.

| Points | What this looks like on this assignment |
| ---: | --- |
| 20 | The system makes a real inconsistency harder to introduce and its changes easier to audit. |
| 15 | Two usable instances share a meaningful rule and the change is traceable. |
| 10 | The design system is coherent but propagation or evidence is thin. |
| 5 | There is a style guide without much proof that it controls two actual use cases. |
| 0 | There is not enough evidence to award quality points. |

## What not to do

- Color alone is not a reliable label.
- Duplicating a component and changing both by hand is acceptable only if you describe it honestly.
- Do not log raw personal data as evidence of a change.

## Submission checklist

Submit one reviewable document or repo landing page through Canvas. Use the four parts above as headings. Link to artifacts and exact evidence beside the relevant part, rather than relying on a transcript. Open the links from a reviewer’s point of view before submitting. Public posting is not required.

- [ ] **Part 1:** Editable component or schema plus a short specification.
- [ ] **Part 2:** A state table with cues and one accessibility or legibility check.
- [ ] **Part 3:** Before/after evidence from two instances and the propagation method.
- [ ] **Part 4:** A versioned change receipt and a reviewer path linking rule to instance.

- [ ] Note what you did, what AI did, what you checked, and what remains uncertain.
- [ ] Remove private inputs, secrets and unrelated conversation history. Verify the instructor can open any retained links.

## Where this goes next

Week 6 will point the agent to this rule rather than loading an entire design system.
