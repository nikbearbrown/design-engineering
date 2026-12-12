# Week 13 · Final Design Critique: Group 1
*You can't watch someone find the obvious after you've told them where it is.*

[Design lecture chapters](README.md) · [Previous](12-personal-branding-and-the-portfolio-story.md) · [Next](14-final-design-critique-and-synthesis.md)

**Lecture source:** Nina Harris, *Mastering 12 Design Principles; The Same 10 Images* (synthesis). Chapter adaptation; worked examples are teaching examples unless noted.

## The song in your head

In 1990, a Stanford graduate student named Elizabeth Newton ran an experiment you can repeat in a minute. She split people into two groups. "Tappers" picked a well-known song, such as "Happy Birthday" or the national anthem, and tapped its rhythm on a table. "Listeners" tried to name the song.

Before the tapping began, Newton asked the tappers to predict how often listeners would get it right. On average, they expected about half. Out of 120 songs tapped, listeners named three: 2.5 percent.

Why the enormous gap? While the tappers tapped, they heard the melody in their heads, the lyrics, the instruments, the whole song. The listeners heard knocking. The tappers couldn't un-hear the song, so they couldn't imagine what the knocking alone sounded like. A year earlier, the economists Colin Camerer, George Loewenstein, and Martin Weber had given the effect a name, the **curse of knowledge**: once you know something, it's very hard to reconstruct what it's like not to know it.

Now picture a final design review. A designer stands beside a screen and walks the room through the page: "Up here is the status, this button submits, and the note below tells you what to do next." Everyone nods. It all looks obvious.

That designer is a tapper. Every control explained in advance is the melody hummed over the knocking. And here's the trap: once you've told viewers where the next step is, you can no longer find out whether they would have found it. The explanation destroys the evidence the review was supposed to collect.

That's why this week's review is built the way it is. You'll show the work and let people use it before you explain it. What they do first, and what happens when something goes wrong, are the evidence. The room's approval isn't.

## Review what a person can actually use

The first final review revisits two lecture ideas: hierarchy should serve a reader's task, and a familiar visual choice should still do deliberate work. Here's the protocol, then the mechanism behind each step.

Open with one clear statement of who the design is for and what they are trying to accomplish. Show the relevant artifact without explaining every control in advance. Ask viewers to describe their first action. Compare what they did with what the composition was intended to make obvious.

### Why one statement of audience and task

Hierarchy only means something relative to a task. A page that makes "Download report" prominent is well organized for someone who came to download a report and badly organized for someone who came to fix an error. So the opening statement does a precise job: it tells viewers which task to attempt, without telling them how to accomplish it.

Compare two openings for the same project (hypothetical):

> **Weak:** "This is the dashboard for our application platform."
>
> **Strong:** "This is for a first-time applicant who has just submitted and wants to know whether anything is missing."

The weak version names the artifact. The strong version names a person and a goal, which is what viewers need in order to act like that person. Notice also what the strong version leaves out: it doesn't mention where the status appears or what the buttons do.

### Why the first action

The first action is where the composition's real hierarchy shows itself. Whatever a person looks at, reads, or reaches for first is what the page actually communicated as the place to start, whatever the designer intended.

There's practitioner research suggesting the first action predicts a great deal. In usability work reported in 2009, Bob Bailey and Cari Wolfson found that participants whose first click on a task was correct went on to complete it about 87 percent of the time, compared with about 46 percent when the first click was wrong. A first action that goes astray doesn't just cost a moment. It sends the person down a path they often don't recover from.

### Why compare, rather than ask

"Did you like it?" and "Was it clear?" are questions viewers answer from taste and politeness. "What would you do first?" is a question they answer by doing. The finding is the gap between the intended first action and the observed one. A match is weak evidence that the hierarchy works. A mismatch is a specific, locatable problem.

**Worked example (hypothetical data).** A presenter shows the applicant page described above and asks five classmates, who haven't seen this version, what they'd do first. The intended first action is to read the status line and then open the missing-item link.

| Viewer | Described first action | Matches intent? |
|---|---|---|
| 1 | Read the large "Application received" banner, then looked for a confirmation number | Partly |
| 2 | Opened the missing-item link | Yes |
| 3 | Clicked "Download PDF" to check what was submitted | No |
| 4 | Read the banner and stopped, assuming everything was fine | No |
| 5 | Read the banner, then the status line, then opened the link | Yes |

Read this as data, not as a vote. Two of five went where intended. More useful is the pattern in the misses: three viewers anchored on the large banner, and one of them stopped there. That points at a specific hypothesis. The banner's size and tone ("received") may be telling people the job is done, outranking the status line that says something is missing. That's a familiar visual choice, the big success banner, doing deliberate work. It's just doing the wrong work for this task.

### How many viewers is enough?

You'll have a handful of viewers, not a study. It helps to know roughly what a handful can find. Jakob Nielsen and Tom Landauer proposed in 1993 that the share of usability problems found with $n$ test users follows

$$\text{share found} = 1 - (1 - L)^n$$

where $L$ is the probability that a single user reveals any given problem. Using an average $L = 0.31$ from projects they studied, one viewer reveals about 31 percent of problems, three reveal about 67 percent, and five about 84 percent.

Use those numbers with care, for two reasons. First, $L$ varies widely between studies and products. Other researchers, testing large shopping sites, found that five users uncovered far fewer problems than the formula predicts. With $L = 0.10$, five viewers find only about 41 percent. Nielsen himself noted the formula holds only for comparable users doing similar things. Second, your viewers are classmates who have watched twelve weeks of design work. They know the conventions and maybe your project. That makes them a biased sample, in a direction you can use: when experienced peers stumble, a newcomer probably will too, so peer failures are strong signals. When peers succeed, that's weak evidence that newcomers will.

## Hold the goal constant and show a second direction

Then show a second direction from earlier design work. Keep the goal and available information constant so the comparison is meaningful.

The reason is the same one behind any controlled comparison. If the second direction also has a different goal, different copy, or more information on screen, and viewers do better with it, you can't tell which change helped. Change one thing, the design, and hold the rest still. This is the same discipline Week 03 asked of archetype readings: draft both before judging either, on the same brief.

Explain what the alternative does better, what it costs, and why a specific piece of evidence tipped your choice. Each of those three parts guards against a different weakness:

- **What it does better** keeps you honest about the road not taken. If you can't name a real strength in the alternative, it wasn't a real alternative.
- **What it costs** forces the trade-off into the open. Every direction gives something up.
- **The evidence that tipped it** separates a decision from a preference. "It felt cleaner" is a preference. "Two of five viewers stopped at the banner in direction A; none did in direction B" is evidence, even if it's small.

## One failure, one recovery, and an access check

Show one failure or recovery state, including an access check when it affects the task. A contrast pass alone does not show a person can recover after an error.

That last sentence deserves unpacking, because it's a common confusion. Week 06 taught the contrast ratio, and a contrast check is valuable: it tells you whether text can be *seen*. But recovering from an error takes more than seeing. The person has to notice that something went wrong, understand what went wrong, and know what to do next.

The accessibility guidelines themselves split these apart. WCAG's Success Criterion 3.3.1, Error Identification (Level A), requires that when an input error is detected automatically, the item in error is identified and the error is described to the user in text. A separate criterion, 3.3.3, Error Suggestion (Level AA), asks that known ways to correct the error be offered. The W3C's own example makes the difference concrete: "Email is not valid" identifies the error, while a message that also gives the expected format both identifies it and suggests the fix. A perfectly high-contrast "Error" in red passes the contrast check and fails at everything recovery requires.

So the failure state you show should answer three questions in front of the room. What does the person see when this goes wrong? Can they tell what went wrong, in text, without relying on color? Do they know what to do next, and does doing it return them to their task? Week 09 called this the least rehearsed surface a product has, which is exactly why it belongs in a final review.

## Make critique usable

Reviewers should name an observation before giving advice. "I thought the small gray sentence was a footnote, but it contained the next step" lets the designer act; "more contrast" can be right without explaining the problem.

The structure is old and well tested outside design. The choreographer Liz Lerman devised her Critical Response Process in 1990 for feedback on works in progress. It runs in four steps: responders first say what was meaningful or striking to them; the artist then asks the responders questions; responders ask the artist neutral questions, with no opinion tucked inside; and only then, with the artist's permission, do responders offer opinions. The principle carries straight into a design review: what you noticed comes before what you'd change, and opinions arrive last.

### From observation to a check

Record the observed behavior, the possible reason, and a check that could distinguish between two repairs.

That three-part record borrows a method from science. In a 1964 paper called "Strong Inference," the biophysicist John Platt argued that fields progress fastest when researchers routinely devise *alternative* hypotheses and then design a crucial experiment whose possible outcomes would rule one or more of them out. A critique note with one explanation and one fix is a single hypothesis. A note with two explanations and a check that separates them is strong inference at the scale of a design review.

**Worked example (teaching example).** Take the reviewer's observation about the small gray sentence.

*Observed behavior.* The viewer treated the gray sentence under the main button as a footnote and didn't act on it, but it contained the next step.

*Two possible reasons.* (A) **Visibility:** the viewer never really read the sentence, because it's small and low in contrast. (B) **Interpretation:** the viewer read it but classified it as fine print, because small gray text under a button is a convention for legal notes and metadata. In reason B, the familiar visual choice did deliberate work. It told the reader "this is secondary," which was the wrong message.

*Two repairs.* For A, raise the sentence's size and contrast. For B, move the instruction into the action itself and write it as an instruction, for example a second button or a line in body-text color beside the primary button that begins with a verb.

*The check that distinguishes them.* Ask the viewer one neutral question: "Did you read the line under the button? What did you take it to be?" "I didn't notice it" supports A. "I thought it was terms and conditions" supports B. If there's time, test two variants with new viewers: the same position at higher contrast (which fixes only A) and the same contrast moved into the action area (which fixes only B).

| Observed behavior | Possible reason | Repair | Distinguishing check |
|---|---|---|---|
| Treated the next-step sentence as a footnote | A: never read it (size, contrast) | Increase size and contrast in place | "Did you read it?" → "No"; higher-contrast variant fixes it |
| | B: read it as fine print (position, convention) | Move it into the action area as an instruction | "What did you take it to be?" → "Fine print"; moved variant fixes it |

Now you can see why "more contrast" can be right without explaining the problem. It's the correct repair for reason A. If the real cause is B, a high-contrast footnote is still a footnote, and the designer has spent a revision on the wrong fix.

*[Figure 1 brief](figures/13-final-design-critique-group-one.md#f01).*
## One priority revision

Presenters take one priority revision and document why.

One, not five, for two reasons. The first is practical: a revision you can finish and test beats five you can only start. The second is about evidence. Next week, revisions get retested, and if you change five things at once and the result improves, you won't know which change did it, or whether one helped while another hurt. One change makes the retest interpretable.

Documenting why means writing the record before you revise: the observation, the hypothesis you're acting on, the repair, and the check you'll run to see whether it worked. That record is the start of the account you'll present in Week 14. Group 2 uses the same criteria in Week 14, so this week's room is also rehearsing the standard it will be held to.

## What would change my mind

The first-action protocol assumes that the first action matters a great deal. For many designs it does. But for specialized tools that people learn once and then use daily, efficiency after training can matter more than the first encounter, and a first-action test can over-reward designs that are easy to start and slow to use. If the review's first-action findings consistently failed to predict how practiced users fared, I'd add a second task to the protocol, run after viewers have done the first one, rather than relying on first actions alone. `[HYPOTHESIS]`

I'm also uneasy about peers as viewers. I argued above that their failures are strong signals and their successes weak ones. If it turned out that classmates and outside newcomers stumbled in *different* places, not just at different rates, the room would be measuring the wrong thing, and the protocol should require at least one viewer from outside the class.

## From lecture to lab

[Open the Week 13 lab and chapter exercises](../../../labs/13-final-reviews-group-one.md).

## Separate class materials

[Existing lab slides](../../../spring-2027/part-b/week-13-final-critique-review-the-experience-neu.html) · [Lab handout](../../../spring-2027/handouts/13.html)
