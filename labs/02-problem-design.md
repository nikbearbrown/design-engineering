# Lab 02 · Pick the first audience for the copy review

**In-class worked example · Nik Bear · about 20 minutes.** This is not the student hand-in.

[Optional projection deck for the live lab](../lab-decks/week-02-brand-architecture-and-clear-choices-neu.html)

## 1. Executive summary

Choose which Jung AI audience to build for first. A clear audience tells us what the first useful version should do and what can wait.

## 2. Introduction: what already exists

**The project:** Jung AI is a local prototype for reviewing the apparent brand voice of a piece of writing. Madison is the AI toolkit we use to work on that project.

The current Jung AI form separates personal copy from organization copy. Personal copy includes a portfolio biography; organization copy includes a website or advertisement. The existing project brief emphasizes a brand editor who needs to review copy before publishing. That is a starting rationale, not proof customers want it.

**Connection to Nina’s lecture:** [Brand architecture](../chapters/design-theory/spring-2027/02-brand-architecture.md). No prior lab is required.

## 3. Methods: how we’ll do it

**Starting data, supplied here:** Candidate A: a brand editor is about to publish a caption and currently rereads a style guide by hand. Candidate B: a job seeker is revising a portfolio biography and currently asks a friend for feedback. These scenarios are fictional. The actual form supports personal and organization modes and refuses a copy type from the wrong mode.

**Tools and access:** Use `Madison write-a-brief` in a supported assistant to draft or critique. Keep a scratch note or whiteboard for the comparison and final decision. No paid API credits, prior files, or clone are required for the in-page walkthrough. An actual Madison run needs an accessible host; if unavailable, work through the supplied example by hand and mark Madison **not run**.

**Work it live:**

1. Write a one-sentence brief for each candidate: role, situation, current workaround and observable outcome.
2. Give Madison the same problem constraints for both options: one short draft, one source quote, no profile storage or automatic posting. Compare which use case this small prototype can show convincingly.
3. Choose one route for this week, list two things you won’t build, and write down a result that would change your mind. If you collect feedback, record whether it came from a peer or an actual target user.

**What to record:** Keep a short row with input or case, where it came from (provided fictional example, saved Jung AI result, or new observation), what actually ran, and your decision. Do not collect personal details.

**Copyable instruction for Madison** (include this lab’s starting data):

```text
Madison, write two comparable creative briefs for the two people above. Give each the same prototype scope. Separate what we can demonstrate now from assumptions about demand; do not invent customer interviews.
```

## 4. Evaluation: how we’ll tell if it works

- **Pass:** Both briefs name a concrete situation and testable outcome. The chosen audience follows from a stated constraint or evidence and includes a reversal condition.
- **Fail or revise:** ‘Everyone who writes’ is not a first audience. A claim about market demand fails without observed evidence.
- **Worked outcome to compare against:** Example choice: prioritize the editor’s one-caption review now. Reconsider if editors can already locate problem lines easily but need consistency across many drafts.

**Next:** [Open the separate student assignment](../assignments/02-problem-design.md). Students use the same method on their own project. The output of this demonstration is not their submission.

## 5. From brand architecture to an AI check

In the [design chapter](../chapters/design-theory/spring-2027/02-brand-architecture.md), the design job was to make the audience’s visible map accurate. In this lab, make the same rule explicit enough that an assistant can check wording without deciding who did the work.

1. **Compare the two views.** For Jung AI, note that “personal” and “organization” are two visible modes, not two separate brands or legal entities. Sketch a customer-facing name for the chosen mode and name what that relationship does and does not imply.
2. **Use the fictional Alex case.** By hand, mark the lead name, the visible relationship for each project, and what the résumé, README, and profile actually say. Then inspect the [contract](fixtures/week-02-architecture/brand-architecture.json), the [checker](fixtures/week-02-architecture/check_architecture.py), and the [three baseline files](fixtures/week-02-architecture/touchpoints/).
3. **Run the baseline, then ask for two alternatives.** Ask Madison to draft a precise Atlas attribution and a Driftline endorsement from the supplied facts. Preserve the input. Inspect both drafts yourself before running the checker on a revised copy. An empty error list means the phrases matched, not that the claims were verified.

From the repository root:

```sh
python3 labs/fixtures/week-02-architecture/check_architecture.py \
  labs/fixtures/week-02-architecture/brand-architecture.json \
  labs/fixtures/week-02-architecture/touchpoints
```

Expected result: the README flags the missing lead name, the retired name and missing endorsement; the profile flags missing team-role wording; the résumé passes. The command exits with status 1 because the failures are intentional. A phrase anywhere in a file can currently pass, and “Atlas — my role: everything” can pass despite being false. For Exercise S3, keep the original and test your revision against a false positive and a false negative.

Record the touchpoint, the visible relationship it claims, the specific wording change, the checker result, and the human sign-off separately. Never ask the model to invent ownership or team attribution.

## 6. Chapter 2 exercises

Each exercise names the objective it tests. Objectives: (1) draw an audience map and distinguish it from ownership; (2) classify a portfolio and identify the driving name; (3) apply the four questions and state the sacrifice; (4) detect and rewrite an overpromising endorsement; (5) audit your own touchpoints and write the rules as a contract.

### Warm-up

**W1.** *(Objective 1 · Easy)* Pick a product you own from a company with several offerings. Draw two diagrams: the ownership structure (look it up) and the audience map built only from touchpoints you actually handled — packaging, app, account, receipt, support email. Circle one place where the two diagrams disagree.

**W2.** *(Objective 2 · Easy)* Classify each as branded house, house of brands, endorsed or hybrid, and name the driving name on a typical touchpoint: Tide; FedEx Office; Courtyard by Marriott; Marriott's portfolio including The Ritz-Carlton; FedEx Kinko's in 2006.

**W3.** *(Objective 2 · Easy)* List every name that appears on your current résumé — yours, project names, team names, course names, employers. Label each as driver, endorser or descriptor on that touchpoint.

### Application

**A1.** *(Objective 3 · Medium)* Imagine a university lab that releases a free public dataset and then launches a paid API built on that dataset, operated by a spinout company the lab's director co-founded. Run the four questions, recommend an architecture, and state in one sentence what your recommendation sacrifices.

**A2.** *(Objective 4 · Medium)* Each of these hypothetical endorsement lines overpromises. Rewrite each so it claims exactly what the endorser controls: (a) "Powered by [Studio]" on a website the studio designed but doesn't host or maintain; (b) "A [University] course" on a course taught by an outside instructor through the university's continuing-education platform; (c) "Built by [your name]" on a four-person team project where you designed the interface.

**A3.** *(Objectives 1, 2 · Medium)* For the Nest case, list every touchpoint that changed between 2016 and 2019. For each, say which of the three questions — who made it, does experience transfer, who stands behind it — it answers differently, and in which direction trust can now flow.

**A4.** *(Objective 3 · Medium)* Use $S = b \times t$ to compare two ways of presenting three projects: all under your name, or each with its own identity across website, README, social account and slide template. Then name one real cost the model ignores, and say whether it makes the separate-identity option look better or worse than the model suggests.

### Synthesis

**S1.** *(Objectives 2, 3 · Harder)* FedEx retired Kinko's. Build the strongest case for keeping "FedEx Kinko's" instead, using the four questions. Then identify the single piece of evidence that would most decisively settle the disagreement between your case and FedEx's decision, and say where you'd look for it.

**S2.** *(Objectives 1, 5 · Harder)* Run the peer test on your real touchpoints with a classmate: all six pairs from your résumé, portfolio, one README and one public profile. Record every mismatch, label it as naming or evidence, fix it, and rerun the test. Submit the before and after audience maps.

**S3.** *(Objectives 4, 5 · Harder)* Extend the contract and checker: (a) add a rule that every named project links to one canonical URL; (b) replace the whole-file check with a proximity check that requires the `must_include` phrase within 200 characters of the project name. Report one false positive and one false negative your improved checker still produces, and explain why no string-matching check can eliminate them.

### Challenge

**C1.** *(Objective 1 · Open-ended)* This chapter's central claim is *draw what people see, not who owns what.* Attack it. Lexus under Toyota and Nest under Alphabet are cases where ownership was real and discoverable but not displayed. When does undisplayed ownership become something the audience is owed? In about 500 words, propose a test that separates acceptable shadow endorsement from concealment, apply it to one real case, and state what evidence would change your mind.

**C2.** *(Objectives 3, 5 · Open-ended)* Look five years ahead. Some of your best work will be owned by an employer, covered by confidentiality agreements, or shipped under a product name you didn't choose. Design the architecture rules for a portfolio that has to present work you can't fully name or show, without overpromising your role. What does the endorsement line look like when the endorser — you — can't say what you endorsed?

## Optional sources and verification

- [Original Jung AI artifact](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/05-conductor-brief/README.md)
- [Recorded evidence and scope of verification](workbench/original-evidence.html?week=02)
- [Instructor verification record](workbench/UPSTREAM.md)
- **What the original work does not establish:** The competing briefs are design options; the repo does not validate customer demand for either mode.
