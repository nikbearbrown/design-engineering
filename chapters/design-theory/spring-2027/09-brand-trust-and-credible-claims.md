# Week 09 · Brand trust and credible claims

[Design lecture chapters](README.md) · [Previous](08-the-same-10-images.md) · [Next](10-brand-consistency-across-channels.md)

**Lecture source:** Nina Harris, *Brand Trust*. Chapter adaptation; worked examples are teaching examples unless noted.

## Trust is earned in the experience

On the afternoon of November 10, 2022, a Twitter account named "Eli Lilly and Co.," with the drugmaker's logo and a blue checkmark beside its name, posted nine words: "We are excited to announce insulin is free now." It wasn't Eli Lilly. The real company's account was @LillyPad, and it spent the evening apologizing to anyone who had been misled by a fake. The tweet stayed up for about six hours. Reports put the next day's drop in Lilly's share price at somewhere between two and four-plus percent, and nobody can say how much of that move the tweet caused. By Friday morning Twitter had paused sign-ups for the program that had sold the impostor its checkmark.

Here's the puzzle. The checkmark on the fake account looked exactly like the checkmark on a real one. Same shape, same blue, same position. For years that mark had meant that Twitter had checked who was behind an account, which is why people trusted it. Days earlier, Twitter had begun selling the same mark to anyone who paid $8 a month. The pixels didn't change. Something invisible behind the pixels did, and the trust people placed in the mark didn't update in time.

So what was the checkmark, really? Not a picture. **A trust cue is a claim about a process.** The blue mark claimed "someone verified this." When the process behind it changed, the claim became false while the cue stayed the same — and every person who relied on the cue was relying on a process that no longer existed.

That's the subject of this week. Nina's lecture distinguishes three signals a person uses to decide whether to rely on something: **competence**, **consistency** and **transparency**. Competence means delivering what was promised. Consistency means a person can rely on that behavior across encounters. Transparency means being candid about the process, its limits, and what happened when things went wrong. A page can look polished and still fail all three. And a caveat — an honest "here's what this doesn't do" — can *build* confidence, when the person can also see a dependable process behind it.

Your projects make claims every day: in a README, on a demo page, in a status message, in the word "verified" on a results screen. Each one is a small checkmark. This chapter teaches you to see what process each claim stands for, and to make the claim no bigger than the process can carry.

### What you'll be able to do

By the end of this chapter, you can:

- **Audit** three surfaces of one project — its homepage, its demo and its failure output — for competence, consistency and transparency, and **locate** where the promise breaks.
- **Decompose** a trust cue into the claim it makes, the process behind it and what it would cost someone to fake, and **explain** why a cue that's free to copy carries no evidence.
- **Narrow** a broad claim until the evidence covers it, including the claims a reader infers but you never wrote.
- **Design** an empty or error state that says what did not happen and how to proceed.
- **Run** a claim ledger on your own project and **test** it with a second reader.

### What you need coming in

Week 02's idea that an endorsement is a claim — "[Studio] Workshops" promises the studio delivers. Week 05's habit of ranking each state of a screen separately, including the failure state. Week 07's accessibility checks. And the midterm critique: if you listed what each distinctive element of your piece claims, start from that list.

Week 08 asked whether your work is recognizably yours. This week asks whether what it says is true. Week 10 asks whether it stays true across every channel where people meet it.

## Three signals a person can observe

### Trust is a bet on behavior you can't watch

Start with what trust *is*, because the definition tells you where design can help. In 1995, Roger Mayer, James Davis and David Schoorman published what became one of the most widely cited models of trust in organizations. They defined trust as a willingness to be vulnerable to another party, based on an expectation that the party will perform some action that matters to you — *irrespective of your ability to monitor or control it*. That last clause is the important one. Trust is what you need when you can't check.

They then separated trust from **trustworthiness** — the qualities of the other party that make trust reasonable — and named three: **ability** (the skills to do the thing), **benevolence** (caring about your interests) and **integrity** (sticking to principles you find acceptable).

Nina's three signals line up with that model, with one revealing difference. Competence is close to ability. Consistency is the observable form of integrity: a party that behaves the same way across encounters is one whose principles you can infer. Transparency is the interesting substitution. Benevolence — whether someone has your interests at heart — is an inference about intentions, and nobody can design an intention onto a screen. Transparency is something a screen *can* do: show the process, show the limits, show what happened. The pairing of Nina's signals with the Mayer model is my interpretation, not the lecture's, but it explains why these three are the right ones for designers. **Each one is a behavior a person can observe in the experience.** That's what the section title means: trust is earned in the experience, because the experience is the only place the person can watch.

### Why looks aren't enough — and why they still matter

Here's the uncomfortable fact behind the lecture's warning that a page can look polished and still fail all three. Looks matter enormously to first judgments. In 2002, B.J. Fogg's Stanford team asked 2,684 people to compare the credibility of pairs of live websites, drawn from 100 sites across ten categories, and to explain their ratings in comments. The most frequent topic was the site's overall design or look, which came up in 46.1 percent of the comments — more often than the information's structure or focus. Fogg's explanation for the pattern is what he called Prominence-Interpretation Theory: people judge credibility from the features they notice, interpreted in whatever way they happen to interpret them. Polish is prominent.

That's exactly why polish is dangerous as a trust strategy. Anything prominent and cheap to produce can be produced by anyone, including people with nothing behind it. Looks get you a first hearing. The three signals are what the person checks once they start relying on you.

### Worked example: three surfaces, one promise

**The problem.** The lecture asks you to compare three surfaces from the same project: its homepage, its demo and what it outputs when something fails. Audit a project this way and find where the promise breaks.

**What's given (teaching example).** A student team has built a soil-moisture sensor that sends readings to a phone app.

- **Homepage:** "Never lose a plant again. Real-time moisture alerts, straight to your phone."
- **Demo:** The sensor goes into a pot of dry soil; within a few seconds the app shows "Thirsty — water today."
- **Failure output:** When the sensor loses Wi-Fi, the app keeps showing the last reading it received, "Healthy," with no timestamp.

**Step 1 — Write the promise once.** The homepage promises two things: alerts happen in real time, and you won't lose a plant. Write those down as the claims every other surface has to carry.

**Step 2 — Check competence on each surface.** The demo delivers a real-time alert. The failure output doesn't: it presents a stale reading as a current one. Competence holds in the good case and fails in the bad case.

**Step 3 — Check consistency.** Would a person get the same behavior on their tenth day as on their first? Only if the Wi-Fi never drops. The behavior is reliable exactly when it matters least.

**Step 4 — Check transparency.** Does any surface say what the system does when it can't reach the sensor? No. The homepage doesn't mention it, the demo doesn't show it, and the failure output hides it.

**Step 5 — Locate the break.** The promise is carried by two surfaces and broken by the third. That's the typical pattern, and it's why the lecture insists on the failure output: homepages and demos are designed for the good case.

**The fix.** Change the failure output first, because that's where the claim is false: "Last reading 3:40 p.m. — sensor offline. Check its Wi-Fi or batteries." Then decide whether to narrow the homepage ("Moisture alerts when your sensor is online") or improve the artifact (send an alert when the sensor goes silent). Either restores the match between promise and behavior.

**Sanity check.** Picture the person who trusted the original version. They went away for a weekend, the sensor dropped offline Friday night, and the app said "Healthy" until they came home to a dead plant. Which surface betrayed them? Not the homepage they read once — the status screen they checked every day. ✓

**The general lesson.** Trust is lost on the surface a person relies on most, and that's usually not the one you designed most carefully. Audit the failure output first.

*[Figure 1: Three surfaces, one promise](figures/09-brand-trust-and-credible-claims.md#f01). Where does the promise stop being true?*

### Transparency when things go wrong: a real case

The third signal is hardest to practice because it costs something. On January 31, 2017, an engineer at GitLab, the code-hosting company, accidentally removed data from the primary database behind GitLab.com while trying to fix a replication problem. Then the team discovered that its backup and restore procedures had failed. They lost about six hours of database data — issues, merge requests, comments and more — though the Git repositories themselves weren't affected.

What made the incident famous was how GitLab handled it. The team posted its working incident document publicly as it went, livestreamed the restoration on YouTube, posted updates on its status account, and ten days later published a detailed postmortem that began with an apology from the CEO and walked through every failed safeguard. Commentators at the time widely praised the transparency, while plenty were also blunt about the failures it revealed.

Notice what the transparency did and didn't do. It didn't make GitLab competent; the backups had failed regardless. What it did was let users see the process — what broke, what was lost, what wasn't, and what was changing — so they could decide for themselves how much to rely on the service afterward. That's the lecture's point about caveats: candor builds confidence only when a person can also see a dependable process behind it. A postmortem that lists fixes is a process. An apology alone is a press release.

### Where students go wrong

Students design trust for the homepage. The homepage is read once; the status screen, the results page and the error message are read every time. Trust is spent where people rely on you, so that's where it has to be earned.

Students treat consistency as visual consistency — same colors, same logo. That's next week's topic and it matters, but the consistency that builds trust is *behavioral*: does the thing do the same thing every time, including the bad times?

And students confuse transparency with volume. Ten paragraphs of disclaimers aren't transparency; they're noise that hides the one limit a person needs. Transparency is the right fact, in the right place, when it's needed.

## A cue is a claim about a process

### What makes a cue count as evidence

Go back to the checkmark and ask a sharper question. Why did the mark mean anything in the first place?

Economists have a precise answer. In 1973, Michael Spence published a model of job-market signaling to explain why credentials work. An employer can't see a candidate's productivity directly, so they look at signals. A signal carries information only if it's *harder to produce for people who lack the quality it signals*. If anyone could get the credential at the same cost, it would tell the employer nothing.

Apply that to every trust cue in a design:

1. **What does the cue claim?** "Verified," "secure," "trusted by," "AI-checked."
2. **What process produces it?** Who checks what, how often, against what standard?
3. **Who can produce the cue without the process?** And what does it cost them?

A cue is evidence to the degree that step 3 is hard. Before November 2022, a blue checkmark was hard to get without being who you claimed to be, because Twitter checked. After, it cost $8, so it stopped being evidence of identity — while still *looking* like evidence, which is worse than no cue at all.

Now apply the same test to the lecture's example: a blue palette. What does a blue palette cost to produce? Nothing. Anyone can choose blue. So a blue palette can't be evidence of competence, whatever associations it carries.

And it does carry associations — that's the subtle part. In a 2012 study, Lauren Labrecque and George Milne found that people linked blue with a competent brand personality, and red with an exciting one. The association is real. But an association isn't evidence. It's a cue anyone can borrow, which is why this week's lab slides are titled *Designing for trust without borrowing it*. Borrowed trust is trust taken from a cue whose process you didn't perform.

Even the association isn't universal. A 2020 study led by Domicele Jonauskaite asked 4,598 people from 30 nations, speaking 22 languages, to associate 20 emotions with 12 color terms. The patterns were broadly shared across nations — and yet a person's nation still predicted their color–emotion associations beyond the shared pattern, with closer similarity among nations that were linguistically or geographically close. That's why the lecture says to test how a design cue reads to *this* audience rather than relying on a universal color-to-emotion rule. A chart that says "blue = trust" is a claim, and it hasn't been tested on your readers.

### Worked example: decomposing the checkmark

**The problem.** Use the three questions to explain why the same blue checkmark was evidence before November 2022 and misleading after.

**Step 1 — Fill in the table.**

| | Before November 2022 | After the paid program launched |
| --- | --- | --- |
| What the cue claims (to a reader) | "This account is who it says it is" | Unchanged — the mark looks the same |
| Process behind it | Twitter checked that the account was authentic, active and notable | A paid subscription |
| Who can produce it without the process | Hard for an impostor | Anyone with $8 a month |
| What the reader can check | Little; they rely on the process | Little; the reader can't see the process changed |

**Step 2 — Find the mismatch.** The first row didn't change. The second and third did. The cue's claim came loose from its process, and the last row shows why readers couldn't notice: they never saw the process, only the mark.

**Step 3 — Ask what would have kept the cue honest.** Either keep the process (verify identity), or change the cue so its claim matches the new process — a different mark for "subscriber." Twitter's own fix pointed the same way: within a day it began attaching separate "official" labels to major corporate accounts, a new cue tied to a different process.

**Sanity check.** Does the decomposition predict the harm? Yes. The damage landed where the cue was trusted most and checked least — a well-known company, a plausible-sounding announcement, readers scrolling past. ✓

**The general lesson.** When you change the process behind a cue, change the cue. A cue that outlives its process is borrowing trust from its own past.

*[Figure 2: A cue is a claim about a process](figures/09-brand-trust-and-credible-claims.md#f02). What changed when the mark stayed the same?*

### A warning about showing your work

Transparency about process works so well that it can be faked too. In 2011, Ryan Buell and Michael Norton ran five experiments simulating online travel and dating searches. When a website showed the work it was doing while people waited, they valued the service more, and even preferred a slower site that showed its work to an instant one that returned identical results. They called the effect the **labor illusion**.

Read the name again. An *illusion*. Their result means a progress display can raise trust whether or not it reflects real work. A spinner that says "Checking 1,200 sources…" is a cue, and it passes every test in this chapter only if something actually checks 1,200 sources. So the rule from the checkmark applies to transparency as well: show the process you actually run, and nothing more.

### Where students go wrong

Students add badges. "Secure," "verified," "AI-powered," a row of client logos. Run each through the three questions. If you can't name the process, or anyone could display the badge without it, the badge is borrowed.

Students cite color psychology as fact. "Blue builds trust" is a cue association, not evidence, and it varies by audience. Test it with your readers or drop the claim.

And students build theatrical progress. An animation that implies work the system isn't doing is the labor illusion used on purpose. It may raise perceived value in the moment. It also creates a claim that someone, someday, will check.

## Narrow the claim until the evidence covers it

### The claim is what the reader takes away

How big is a claim? Not as big as the words. As big as what a reasonable reader concludes.

U.S. advertising law has worked with this problem for decades, and its logic is useful even far from advertising. In 1984 the Federal Trade Commission issued a policy statement on advertising substantiation, building on its 1972 *Pfizer* decision. Its core requirement is that advertisers have a **reasonable basis** for objective claims *before* they make them. The FTC's own training materials draw out two consequences: an advertiser is responsible for the reasonable interpretations of a claim, not just the one it intended, and it has to substantiate implied claims as well as express ones. When an ad doesn't say what level of support it has, consumers are assumed to expect that the advertiser has a reasonable basis. (That's the regulatory logic; this chapter isn't legal advice, and student projects aren't usually ads. The logic applies anyway.)

Put that next to the lecture's instruction for your own project: write down what a new reader would expect after seeing a claim, what the work can actually show, and the discrepancy. That's the same procedure. The "new reader's expectation" is the implied claim, and the discrepancy is the part you can't substantiate.

There are two honest ways to close a discrepancy, and the lecture names both: **replace the broad claim, or improve the artifact.** Narrow the words to fit the evidence, or build the evidence to fit the words. The dishonest third way — leave the gap and hope nobody checks — is how cues outlive their processes.

### Why the narrow claim isn't a weak claim

Students worry that narrowing a claim makes the work sound smaller. The research on two-sided messages — messages that include some negative or limiting information alongside the positive — says it's more complicated than that. Martin Eisend's 2006 meta-analysis of two-sided advertising found that including limitations tends to raise the credibility of the source. It also found a curvilinear relationship between the amount of negative information and attitude toward the brand: some limiting information helps, and too much starts to hurt. A 2022 study by José Mauro da Costa Hernandez and colleagues added a boundary: two-sided messages increased purchase intentions through higher credibility, but only among consumers who were more skeptical of advertising. Less skeptical people trusted both versions equally.

That's the lecture's claim about caveats with its conditions attached. A caveat builds confidence when it's specific, proportionate and paired with a visible process — and the audience most likely to reward it is the skeptical one. For a technical audience reading your README, that's most of them.

### Worked example: an evidence summary

**The problem.** A service claims its reports are "verified." Visitors see a polished summary, but it offers no source and turns partial coverage into a definitive answer. Redesign the summary so the claim matches what was actually done.

**What's given (teaching example).** The service checks public court records for a name. On the request in question it queried four county record systems on December 1, 2026. Three responded; one, County D, was unavailable. It found no matching records in the three that responded. The current summary reads, in large green type: **"Verified: no records found."**

**Step 1 — What does a new reader expect?** That every relevant source was checked and nothing turned up. "Verified" implies completeness; "no records" implies a clean result. Those are the implied claims.

**Step 2 — What can the work actually show?** Three of four sources were searched on one date, with no matches in those three. That's 75 percent coverage of the sources the service itself considers relevant, and nothing at all about County D.

**Step 3 — Name the discrepancy.** The summary turns "no matches in three of four sources" into "nothing exists." A reader who relies on it is relying on a search that didn't happen.

**Step 4 — Write the narrower claim.** Give the person exactly what was checked, as of when, and what wasn't:

> **No matching records in 3 of 4 county systems** · searched December 1, 2026
> Counties A, B and C searched. **County D was unavailable** — this report does not cover it.
> [View the County A search result]   [Retry County D]

**Step 5 — Put the evidence next to the claim.** One traceable piece of evidence — a link to a single search result, with its source and timestamp — sits directly beside the claim it supports, not in a footnote. A person who wants to check can check one thing in one click. That one link does more than a page of methodology, because it turns the claim from "trust us" into "here, look."

**Step 6 — Design the empty and error states.** The lecture's instruction is to say what did not happen and how to proceed:

- *Source unavailable:* "We couldn't reach County D's records. This report doesn't include County D. Retry now, or search County D directly."
- *Nothing searched at all:* "No search was completed. No result is shown because no records were checked." — never an empty page that looks like a clean result.

**Sanity check.** Ask the question from the opening: what process does each cue stand for? The old green "Verified" stood for a complete search that didn't happen. Every element of the new summary stands for something that did: three searches, one date, one unavailable source, one link to an actual result. The new version is less impressive and entirely true — and a skeptical reader now has something to rely on. ✓

**The general lesson.** "Verified" is a word that claims a process. If you use it, name the process — what was checked, as of when, and what wasn't — and put one piece of evidence beside it.

*[Figure 3: What does "verified" mean here?](figures/09-brand-trust-and-credible-claims.md#f03). Which records were checked, and which weren't?*

### Where students go wrong

Students narrow the claim and hide the narrowing. "Verified*" with the coverage in a footnote is the broad claim with a legal disclaimer. Put the limit in the claim itself.

Students treat an empty state as no state. An empty result screen is a claim — "there's nothing here" — and a blank page makes it whether or not anything was searched. Every empty state has to say whether it's empty because nothing exists or because nothing was checked.

And students forget the implied claim. You wrote "AI-checked"; the reader heard "correct." You're responsible for what the reader reasonably heard, so test it with a reader.

## Putting it together: the claim ledger

Here's the whole method as one tool you can run on any project. It's the lecture's exercise, given columns.

| Column | What goes in it |
| --- | --- |
| Claim | The exact words, and where they appear |
| Implied claim | What a new reader would expect after seeing it |
| What the work can show | The process and evidence that actually exist |
| Discrepancy | The gap between the second and third columns |
| Fix | Narrow the claim, or improve the artifact — say which |
| Second reader | What they'd rely on now, and what they'd still want to check |

The last column is the test. After you've fixed the claim, ask a second reader — someone who hasn't seen your project — two questions: what would you rely on now, and what would you still want to check? If what they'd rely on matches what your work can show, the claim is calibrated. If they'd still want to check something you can't show, you've found the next row of the ledger.

### Worked example: a status that claims approval

The Week 09 lab uses Jung AI, the course's local prototype for reviewing the apparent brand voice of a piece of writing. Its data-only recipe, replayed on 201 saved records, kept 179 and rejected 22, with zero model calls. The first automated check, Gate 0, passed; Gates 1 and 2 flagged issues for review. No current human approval is recorded. Suppose the run's status screen showed a single green badge: **"Approved ✓."**

Run the ledger:

- **Claim:** "Approved ✓," on the run summary.
- **Implied claim:** A person reviewed this run and authorized it to proceed.
- **What the work can show:** One automated gate passed. Two gates raised flags. Nobody has signed anything for this run; the only approval text in the log is an earlier statement from the project owner, not a new signature for this run.
- **Discrepancy:** An automated pass is being presented as human authorization — the same mistake as the checkmark, a cue whose claim has come loose from its process.
- **Fix:** Separate the three things the badge was blending: *Automated checks: Gate 0 passed · Gates 1–2 flagged for review · Human approval: pending.* The approval line stays empty until an actual person signs, for this run, with a stated scope.
- **Second reader:** Shown the new status, they say they'd rely on the automated result and wouldn't treat the run as authorized. That's the right reading.

This is where design meets engineering in this course. The lab builds this exact status and the approval receipt behind it. The chapter's job was to explain *why*: a green badge is a trust cue, and its process has to be visible.

*[Figure 4: Passed is not approved](figures/09-brand-trust-and-credible-claims.md#f04). Which line would a person rely on, and who stands behind it?*

## What would change my mind

I've argued that narrow, process-backed claims build more durable trust than broad ones. Here's where that could break.

**Narrow claims win.** `[contested]` The two-sided-message research supports this for credibility, and especially for skeptical audiences. It doesn't show that narrow claims win attention, sign-ups or funding in every market, and the Hernandez study found no credibility advantage among less skeptical consumers. If you showed me evidence that, for some audiences, broad claims backed by the same work consistently lead to *better long-run outcomes* — not just more clicks — I'd teach the narrow claim as an ethical requirement rather than a strategic one. It would still be required. It would stop being free.

**Real process beats theatrical process.** `[HYPOTHESIS]` Buell and Norton showed that displaying effort raises perceived value; their studies don't separate effort that's real from effort that's staged. My claim is that staged process collapses after the first failure, when people find out the spinner meant nothing, while real process survives because it explains the failure. I haven't seen a study that tests this directly. It's the experiment I'd most like a student to run.

**Color is irrelevant.** I'm not claiming that, and you shouldn't either. Labrecque and Milne found real associations between color and brand personality. The narrower claim is the one I'll defend: an association isn't evidence of the quality it suggests, and the association itself varies by audience.

## Chapter summary

You can now look at any trust cue — a checkmark, a badge, a green status, the word "verified" — and ask what process it stands for, who could produce it without that process, and what a reader would conclude from it. You can audit three surfaces of one project and find where competence, consistency or transparency breaks, starting with the failure output. You can narrow a broad claim to what the evidence covers, put one traceable piece of evidence beside it, and design empty and error states that say what didn't happen. And you can run a claim ledger on your own work and test it with a second reader.

**The one idea that matters most:** a trust cue is a claim about a process. When the process changes, the cue has to change with it.

**The mistake to watch for:** letting a cue outlive its process — "verified" after coverage became partial, "approved" after an automated pass, a progress display for work that isn't happening. It looks like confidence until someone relies on it.

**The Feynman test:** you should be able to explain to a classmate, with the checkmark example, why a mark that looked identical before and after November 2022 meant something different — and then find the equivalent cue in their own project.

## Connections forward

This week tested one claim at a time. Next week, Week 10, tests whether claims hold up across channels: whether the promise on your homepage is the same promise in your README, your demo video, your social posts and your error messages. Consistency was one of this week's three signals, but only within a single experience. Across channels it gets harder, because each channel is written at a different time, often by a different person — or by an agent. Bring your claim ledger forward. Next week you'll add a column for every channel where each claim appears.

## From lecture to lab

The [Week 9 AI lab](../../../labs/09-trust-human-intervention.md) takes the last worked example and builds it: a review gate that keeps automated checks, flagged findings and named human approval visibly separate, with a receipt that leaves the signer and date blank until a person actually signs. The chapter exercises are in the lab.

## Sources

- Nina Harris, *Brand Trust*. Course lecture deck.
- Roger C. Mayer, James H. Davis and F. David Schoorman (1995), "An Integrative Model of Organizational Trust," *Academy of Management Review* 20(3): 709–734. [doi:10.2307/258792](https://doi.org/10.2307/258792)
- B.J. Fogg et al. (2002), *How Do People Evaluate a Web Site's Credibility? Results from a Large Study*, Stanford Persuasive Technology Lab with Consumer WebWatch. [Consumer Reports summary](https://advocacy.consumerreports.org/research/how-do-people-evaluate-a-web-sites-credibility). On Prominence-Interpretation Theory, see [Nielsen Norman Group](https://www.nngroup.com/articles/prominence-interpretation-theory/).
- GitLab (2017), [Postmortem of database outage of January 31](https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/) and [GitLab.com database incident](https://about.gitlab.com/blog/gitlab-dot-com-database-incident).
- Michael Spence (1973), "Job Market Signaling," *Quarterly Journal of Economics* 87(3): 355–374.
- Coverage of the November 2022 impersonation: [Snopes](https://www.snopes.com/fact-check/eli-lilly-free-insulin/); [Fortune](https://fortune.com/2022/11/11/no-free-insulin-eli-lilly-casualty-of-elon-musk-twitter-blue-verification-mess/); [ASIS Security Management](https://www.asisonline.org/security-management-magazine/latest-news/today-in-security/2022/november/twitter-verification-impersonation-misinformation-reputational-risk/), which quotes Twitter's own description of the changed checkmark.
- Lauren I. Labrecque and George R. Milne (2012), "Exciting red and competent blue: the importance of color in marketing," *Journal of the Academy of Marketing Science* 40(5): 711–727. [doi:10.1007/s11747-010-0245-y](https://doi.org/10.1007/s11747-010-0245-y)
- Domicele Jonauskaite et al. (2020), "Universal Patterns in Color-Emotion Associations Are Further Shaped by Linguistic and Geographic Proximity," *Psychological Science* 31(10): 1245–1260. [doi:10.1177/0956797620948810](https://doi.org/10.1177/0956797620948810)
- Ryan W. Buell and Michael I. Norton (2011), "The Labor Illusion: How Operational Transparency Increases Perceived Value," *Management Science* 57(9): 1564–1579. [doi:10.1287/mnsc.1110.1376](https://doi.org/10.1287/mnsc.1110.1376)
- Federal Trade Commission (1984), [Policy Statement Regarding Advertising Substantiation](https://www.ftc.gov/sites/default/files/attachments/training-materials/policy_substantiation.pdf), appended to *Thompson Medical Co.*, 104 F.T.C. 648, 839; FTC [training materials on substantiation](https://www.ftc.gov/sites/default/files/attachments/training-materials/substantiation.pdf).
- Martin Eisend (2006), "Two-sided advertising: A meta-analysis," *International Journal of Research in Marketing* 23: 187–198.
- José Mauro da Costa Hernandez, Murilo Carrazedo Marques da Costa Filho and Maria Paula Veronezi Strano (2022), "When transparency pays off: Enticing sceptical consumers with two-sided advertising," *International Journal of Consumer Studies*.
