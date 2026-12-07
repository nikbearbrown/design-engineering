# Week 6 assignment · Build and evaluate a context index

[Chapter](../chapters/06-design-context.md) · [Nina’s lecture slot](../lectures/week-06-brand-voice-and-storytelling-neu.html) · [Nik Bear’s worked lab](../labs/06-design-context.md) · [Grading guide](README.md)

**When:** One week after the corresponding lab; Canvas confirms the actual deadline. **Points:** 100 points (80 requirements + up to 20 relative quality).

## What you are building and why

Give an agent a short index to the right rules and verified sources, then test whether focused context improves the result.

Giving an AI more material is not always the same as giving it better context. Evaluate whether a small index helps the tool find the right evidence for one repeated task.

The Jung AI lab demonstrates the method. Use your own project or an instructor-approved variant for the assignment. Do not submit the worked demo unchanged.

## Start here

Gather these before you begin:

- One repeated task from your project
- At least one approved source and one narrow rule from Week 5 or earlier
- An approved assistant and a place to save redacted prompts and outputs

**Scope for this assignment:** Do one paired comparison with the same task and input. Three or more repeated pairs may strengthen a claim but are not required. A tie or inconclusive outcome is acceptable.

If you are stuck, return to the worked lab and reproduce its smallest step on a safe sample before expanding. If access blocks a tool, report the exact blocker, use the course-approved route, and label what is simulated or unverified.

## Choose your implementation route

- **Creative:** Curate a brand kit and exercise one Figma-based or manual handoff.
- **Creative Engineer:** Test a Figma MCP handoff where access permits, with a documented alternative.
- **Engineering:** Build a small context manifest with source scope and missing-source behavior.

Use the same task and rubric whichever route you choose. Do not drop a required comparison or check because one route builds less code. A mock interface and a genuine AI run are different artifacts; label both.

## Assignment instructions

### Part 1. Small entry and source index (20 points)

1. Create a short entry file or equivalent index. Name when to open each reference rather than pasting the reference into it. **(8 pts)**
2. Point to a design or behavior rule, a verified source, and one exception or condition for stopping. **(8 pts)**
3. For each pointer, add a locator or version and state whether it is authoritative, user-provided, or illustrative. **(4 pts)**

**Illustrative example, not a result to copy:** For brand voice, read voice.md#clinical-not-conversational; source examples are reference only; missing proof means mark unknown.

**Deliverable:** An index and reachable references with status and when-to-load notes.

### Part 2. Comparable run setup (20 points)

1. Define one task and freeze its input. Choose two outputs to compare, such as broad context versus indexed task-specific context. **(8 pts)**
2. Keep model, task wording and settings constant where possible; note any difference you could not control. **(8 pts)**
3. Declare what you will inspect before the runs: quote correctness, rule use, irrelevant detail, or a similar concrete criterion. **(4 pts)**

**Illustrative example, not a result to copy:** Same caption, same assistant and expected quote. Change only how supporting rules are supplied.

**Deliverable:** A comparison card and two recorded input packages or redacted prompts.

### Part 3. Traceable observations (20 points)

1. Run both cases and preserve the actual output or transparently document why an approved fallback was used. **(8 pts)**
2. Open one source or rule referenced by each output and check whether the output used it correctly. **(8 pts)**
3. Record discrepancies, missing context, and one concrete observation. Do not equate shorter with more correct. **(4 pts)**

**Illustrative example, not a result to copy:** Indexed run used the approved voice rule; broad run quoted a retired draft. One pair does not establish a general advantage.

**Deliverable:** Both outputs plus a short, linked comparison against the declared criterion.

### Part 4. Defensible recommendation (20 points)

1. Recommend what should stay in the entry file and what should load only when needed. **(8 pts)**
2. State what you would do when evidence conflicts or is unavailable and what a single run cannot prove. **(8 pts)**
3. Publish the final index internally and state the next sample or question you would use to retest it. **(4 pts)**

**Illustrative example, not a result to copy:** Keep a task index and status rule; open examples by topic. New test: a different audience with conflicting style directions.

**Deliverable:** Final index, recommendation, limits and a repeatable next check.

## Copyable starting template

Use this to open a blank page. It is a starting structure, not a substitute for the four deliverables.

```text
Task and fixed test input: ...
Pointer → when to load → source/version: ...
Condition A / condition B: ...
Criterion and observed difference: ...
Keep / load on demand / unresolved: ...
```

## Grading at a glance

| Part | Full-credit standard | Points |
| --- | --- | ---: |
| 1. Small entry and source index | Locate applicable instructions, trusted reference and an exception from a small index. | 20 |
| 2. Comparable run setup | Use the same sample and document which settings and context differed. | 20 |
| 3. Traceable observations | Link both actual outputs and compare source use or another declared criterion. | 20 |
| 4. Defensible recommendation | Explain any limits and recommend which context should load when. | 20 |
| **Core total** | All four parts above | **80** |

Each part shows its three scored checks (8 + 8 + 4). A complete, checkable item earns its listed points; useful but incomplete evidence earns partial credit. Missing, inaccessible, or unsupported evidence does not earn points for that item. Do not count visual polish as a substitute for evidence.

### Relative quality (up to 20 points)

**What stands out on this assignment:** The index helps retrieve the right evidence without making the task brittle.

Compare judgment, craft and usefulness of evidence within the same assignment, regardless of route. These are quality anchors, not quotas.

| Points | What this looks like on this assignment |
| ---: | --- |
| 20 | The comparison justifies a focused, traceable context strategy without overclaiming. |
| 15 | The run evidence supports a practical change and clearly names its limits. |
| 10 | The index is usable, but the comparison does little to distinguish its effect. |
| 5 | The submission asserts improvements without comparable runs or source checks. |
| 0 | There is not enough evidence to award quality points. |

## What not to do

- Do not quietly tune one variant after seeing its first output.
- A reachable document does not prove the model used the right passage.
- Do not paste secrets into prompts.

## Submission checklist

Submit one reviewable document or repo landing page through Canvas. Use the four parts above as headings. Link to artifacts and exact evidence beside the relevant part, rather than relying on a transcript. Open the links from a reviewer’s point of view before submitting. Public posting is not required.

- [ ] **Part 1:** An index and reachable references with status and when-to-load notes.
- [ ] **Part 2:** A comparison card and two recorded input packages or redacted prompts.
- [ ] **Part 3:** Both outputs plus a short, linked comparison against the declared criterion.
- [ ] **Part 4:** Final index, recommendation, limits and a repeatable next check.

- [ ] Note what you did, what AI did, what you checked, and what remains uncertain.
- [ ] Remove private inputs, secrets and unrelated conversation history. Verify the instructor can open any retained links.

## Where this goes next

The index becomes the context package for the bounded loop in Week 7.
