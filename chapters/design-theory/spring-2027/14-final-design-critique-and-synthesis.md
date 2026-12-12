# Week 14 · Final Design Critique: Group 2 and Synthesis
*Measure the revision by what a person can now do, and every claim by how far it honestly travels.*

[Design lecture chapters](README.md) · [Previous](13-final-design-critique-group-one.md)

**Lecture source:** Nina Harris, *The Same 10 Images; Brand Trust; Brand Storytelling: Building Your Personal Brand Voice* (synthesis). Chapter adaptation; worked examples are teaching examples unless noted.

## A button and a sentence

In 2009, the usability consultant Jared Spool published an article about a form on a large retailer's website. It was about as simple as forms get: two fields, Email Address and Password, two buttons, Login and Register, and a Forgot Password link. Shoppers met it right after pressing Checkout.

In Spool's account, his team's usability testing showed the form was stopping people. First-time shoppers resented being made to register; one told the researchers they weren't there to enter a relationship, they just wanted to buy something. Returning shoppers often couldn't remember which email or password they'd used. The fix, as Spool tells it, was small. The designers replaced the Register button with a Continue button and added one sentence explaining that you don't need an account to buy, and that you can create one during checkout if you want faster purchases later.

The results, again in Spool's telling: the number of customers completing purchases went up 45 percent, the extra purchases brought in $15 million the first month, and the site saw an additional $300 million in the first year.

Notice how little changed on the screen. One label and one sentence. Almost no pixels. What changed was what a person could *do*: buy something without first agreeing to a relationship they didn't want. That's the measure of a revision this chapter asks you to use.

Now apply Week 09's discipline to the story itself, because it's a perfect specimen. What do we know? That a well-known practitioner published this account. What was observed in one context? Large effects on one unnamed retailer's site, as reported by the consultant who recommended the change; the retailer isn't named and the data isn't public. What remains untested? Whether removing forced registration produces anything like a 45 percent lift anywhere else. The *principle*, don't put an obligation between a person's intent and their action, plausibly travels to thousands of other checkouts. The *numbers* don't travel at all. Keeping those apart is the second half of this week's work.

## Show the revision, not just the finished artifact

Use the same design review standard as Week 13. Start with the audience and their task. Show the path through the artifact, one consequence of a failure, and the evidence behind a design choice. Then compare a before and after. The important distinction is what the user can now understand or do, not how many pixels changed.

A before-and-after is a retest, and retests have their own traps. Three matter here.

**Same task, same information.** Week 13's rule for comparing two directions applies to comparing two versions. If the "after" also has clearer copy, an extra hint, or a friendlier task description, you can't credit the design change.

**New viewers, if you can get them.** People who saw the "before" have already learned the task. Shown the "after," they may do better simply because they've done it once, a practice effect, and that improvement would appear even if the revision changed nothing. Fresh viewers for the retest remove that explanation.

**Expect some improvement by chance.** You chose your priority revision because something went badly in Week 13. Things that go unusually badly in one small test often look better in the next one even with no change, because part of the first result was bad luck. Statisticians call this regression toward the mean. It's not a reason to distrust every improvement, only a reason not to oversell a small one.

**Worked example (hypothetical data).** Return to the applicant page from Week 13's worked example. In that review, two of five viewers found the missing-item link; the others anchored on the large "received" banner, and a reviewer read the next-step sentence as fine print. Suppose the presenter's priority revision moved the instruction into the action area as a line beginning with a verb. In a retest with five *new* viewers and the same task statement, four of five found the link.

That looks like a big improvement: 40 percent to 80 percent. How sure should anyone be? Week 10 introduced the Wilson score interval for exactly this situation, a proportion from a small sample. For 2 of 5, the 95 percent interval runs from about 0.12 to 0.77. For 4 of 5, it runs from about 0.38 to 0.96.

<!-- → [CHART: two horizontal interval bars on a shared 0–1 axis. "Before: 2 of 5" from 0.12 to 0.77 with a dot at 0.40; "After: 4 of 5" from 0.38 to 0.96 with a dot at 0.80. Shade the overlap region between 0.38 and 0.77. Student should see that a large observed jump can still leave overlapping uncertainty with five viewers per version.] -->

The intervals overlap. With five viewers per version, these results can't rule out that the two versions perform similarly. That doesn't make the revision a failure. The pattern points the right way, and the viewers who succeeded can say what they saw. It means the honest report is something like: "Four of five new viewers found the next step, up from two of five before the change. The samples are small, so this is consistent with an improvement rather than proof of one." That sentence is more credible than "the redesign doubled task success," and Week 09 explained why.

Here's how to lay out the comparison so the room sees the person, not the pixels.

| | Before | After |
|---|---|---|
| What changed on screen | Next step in small gray text under the button | Next step as a verb-first line beside the button |
| What the person can now do | Most viewers anchored on the banner; one stopped there, believing they were finished | Most viewers found and opened the missing-item link |
| Evidence | 2 of 5 viewers (earlier review) | 4 of 5 new viewers (retest, same task) |
| What's still uncertain | | Small samples; untested on a phone |

## Separate what transfers from what was local

Return to the trust lecture: report what you know, what you observed in one context, and what remains untested. A clearer status label might transfer to another tool. A particular layout that worked on a desktop might not survive on a phone. Say which design principle travels and which result would need a new check.

There's a useful test for which is which. A finding **transfers** when the *reason* it worked doesn't depend on the context. A finding is **local** when it depends on conditions you never varied: screen size, audience, language, how often people use the tool, what they were doing just before.

Run that test on the worked example. Why did the revision work? Because the instruction now sat where people's attention already was, beside the button, and because it read as an instruction instead of fine print. The second reason, writing the next step as a verb-first instruction instead of styling it as metadata, doesn't depend much on screen size. It probably travels. The first reason depends heavily on layout. On a narrow phone screen, the line beside the button may wrap and stack below it, back into the position where Week 13's viewers ignored it. The very failure you fixed could return in a context you didn't test.

| Claim | Bin | What would need a new check |
|---|---|---|
| Writing the next step as a verb-first instruction helps people act on it | Principle; plausibly transfers | Another task and audience, to see whether it holds |
| Placing it beside the button raised success from 2 of 5 to 4 of 5 | Observed in one context | A phone layout; more viewers |
| The revised page works for screen-reader users | Untested | A screen-reader pass through the task, including the failure state |

This is the same move as keeping the principle of the $300 million story and dropping its numbers. It's also Week 10's lesson applied to your own results: a claim compressed into a portfolio sentence must not silently broaden. "Improved task success on desktop with five viewers" and "improved task success" are different claims.

## A portfolio account someone else can retell

Close with a portfolio account someone else can retell. Name the original decision, the competing direction, the observation that prompted a change, and what happened on retest.

"Someone else can retell" is a demanding standard, and it's the right one. A portfolio account gets compressed every time it travels: a reviewer reads it, then summarizes it to a hiring manager in two sentences. Week 10's deletion test tells you what has to survive that compression. The decision, the alternative, the observation, and the retest result are load-bearing: remove any one, and the listener can no longer tell whether you made a choice or just made a thing.

### Separating your work, the team's, and the tool's

Separate your work from the team's and from tool output. Scholarly publishing has a ready model for the first part. The Contributor Roles Taxonomy, known as CRediT and approved as an American national standard in 2022, defines fourteen roles people play in research, including conceptualization, methodology, investigation, software, visualization, and writing, and it lets each contributor be marked as lead, equal, or supporting. You don't need all fourteen for a design project. But the idea transfers: name contributions by role, not with a vague "we."

Tool output needs its own line, for reasons Week 11 laid out. Generated images, code, and copy raise separate questions about terms, copyright, and others' rights. And an honest account of a generative tool's part makes your own judgment *more* visible, because it shows what you selected, rejected, and changed.

Here's what a retellable account can look like (hypothetical project and team):

> **Applicant status page, final project.** I led the interaction design and ran both review rounds; Priya led the visual design and Sam built the prototype. Illustrations were generated with an image tool and then edited by Priya; the generation record is in the project's asset log.
>
> Our original decision was a large "Application received" banner to reassure applicants. The competing direction put the missing-items status first. In the Week 13 review, three of five viewers anchored on the banner and one stopped there, believing they were done; one viewer read the next-step sentence as fine print. I moved the next step beside the main button and rewrote it as an instruction. On retest with five new viewers, four of five found it, up from two of five. The samples are small and we only tested on desktop.
>
> Still open: on a phone, the instruction may wrap below the button, where viewers ignored it before. Next round, I'd test the phone layout with at least five new viewers. If fewer than four find the next step, the placement fix doesn't travel and needs its own mobile design.

Check it against the source's requirements. Original decision: the banner. Competing direction: status first. Observation: viewers anchored on the banner; the sentence read as fine print. Retest: four of five, with its limits stated. Contributions: by role, with tool output named. And one more element, which deserves its own section.

## Keep one question open on purpose

Keep one unresolved concern visible and say what would count as evidence in the next round.

This can feel like confessing a weakness in the one document meant to show your strengths. Week 09 explained why it usually works the other way. A caveat raises confidence when competence is visible, and stealing your own thunder, naming the limit before someone else finds it, reads as candor rather than as an admission. The concern also does something no amount of polish can do: it shows the reader how you think about evidence. "Still open, and here's what would settle it" is a sentence only someone who understands their own work can write.

The phrase "what would count as evidence" matters as much as the concern itself. "We'd like to test more" names a wish. "If fewer than four of five new viewers find the next step on a phone, the placement fix doesn't travel" names a result that could prove you wrong. You may have noticed that every chapter in this sequence ended with a section called "What would change my mind." This is that habit, turned on your own work.

## Closing the sequence

This final review closes the lecture sequence without claiming that every question about the design is settled.

Look back at what the weeks have had in common. Week 03 asked you to compare two archetype readings against evidence instead of assigning one. Week 06 turned colors, type, and logos into roles with constraints you can check. Week 09 made calibrated trust the goal rather than maximum trust. Week 10 asked what must survive when a claim is compressed for a new channel. Week 11 tied permission to a specific use and asked for decisions someone else could replay. Week 13 put observation before advice and asked for checks that could tell two repairs apart.

Underneath all of them is one practice. Make a claim, whether it's about character, legibility, trust, consistency, rights, or usability. Check it against what a person actually does. Write the decision down so someone else could retrace it. And say plainly how far the evidence reaches. A designer who works that way will be wrong regularly, like everyone, but will find out sooner, and will be believed when they say they've fixed it.

## What would change my mind

I've asked you to keep one unresolved concern in your portfolio account. That advice rests on the Week 09 research about candor and on my judgment about how thoughtful reviewers read. It could be wrong for the setting that matters most to you. If hiring reviewers consistently preferred polished case studies with no open questions, and rated accounts with a visible concern as less competent, then my advice would be costing students opportunities, and I'd change it: keep the concern in the working record and the interview, but out of the first-glance portfolio page. That's a testable question, and I don't know the answer for design hiring. `[HYPOTHESIS]`

The transfer bins have a weakness too. They depend on designers sorting their own results honestly, and people are generous with their own findings. If students' "transfers" claims failed at the same rate as their "observed in one context" claims when actually retested, the bins would be decoration, and the sorting should be done by a second reader instead of by the designer.

## From lecture to lab

[Open the Week 14 lab and chapter exercises](../../../labs/14-final-reviews-synthesis.md).

## Separate class materials

[Existing lab slides](../../../spring-2027/part-b/week-14-final-critique-revision-tradeoffs-and-transfer-neu.html) · [Lab handout](../../../spring-2027/handouts/14.html)
