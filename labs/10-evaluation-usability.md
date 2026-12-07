# Lab 10 · Test the quote checker against the wrong cases

**Nik Bear · live Jung AI build using Madison.** This is the worked class example, not the student hand-in.

| From Nina’s lecture | What changes in Jung AI | What to show before moving on |
| --- | --- | --- |
| [A test has to be able to disagree](../lectures/10-evaluation-usability.html) | Control/negative/irrelevance test suite | A regression suite with a deliberate failing weak check and a separate human evaluation boundary. |

**Project reference:** [assignments/04-scale-and-intelligence/pipeline/check_handoff.py](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/04-scale-and-intelligence/pipeline/check_handoff.py). The lab is a safe classroom adaptation of that source, not a change to the original Jung AI repo.

## Get the screen ready

Start from [Week 9 checkpoint](workbench/09-approval.md). Open the [Week 10 starter → worked checkpoint](workbench/10-falsifiability.md). Load [Madison](https://github.com/nikbearbrown/madison) using an approved assistant. The local workbench does not call any model or external service.

## Work it live

1. **Name the design problem (2 min).** Bring back Nina’s question: *What does the script check that a human does not need to? What still needs a human?* Point to the specific part of the product you will change.
2. **Make the change (8–12 min).** Use `Madison check-claims` for a draft or critique, then make the edit yourself. Ask Madison to propose what a quote check can prove, then run the prepared weak and scoped checks separately. The weak checker accepts nonempty quotes; it should fail on the planted absent-quote case. The scoped checker verifies text presence and still passes a real but irrelevant quote. Add an explicit human task about whether the quote supports the label.
3. **Show the contrast (4–6 min).** Run the checks and inspect the exact expected failure. In a peer check, ask for the argument connecting the quote to the label, not simply a thumbs-up. Keep that judgment out of the deterministic validity claim.

### Replay the prepared check

From the course repo or unzipped course packet root:

```sh
python3 labs/workbench/run.py 10
python3 labs/workbench/run.py --check weak  # expected: one failed test
python3 labs/workbench/run.py --check scoped  # expected: all three tests pass
```

This command replays course data, not an AI response. Use the visible classroom interface or edit the starter artifact during class, then compare your result with the prepared checkpoint. If live Madison does not run, show the local behavior and mark the model step **not run**.

**What this does not prove:** Literal quote presence is useful, but it is not proof of archetype accuracy, validity, or usefulness.

## Give students their next step

Open the [one-week assignment](../assignments/10-evaluation-usability.md). Point to the part that applies the same method on their own project. They submit their own equivalent artifact and evidence, not the classroom checkpoint.
