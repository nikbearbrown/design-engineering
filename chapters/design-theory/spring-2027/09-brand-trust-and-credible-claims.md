# Week 09 · Brand trust and credible claims
*Trust is a prediction the reader makes about you. Your job is to make it accurate, not large.*

[Design lecture chapters](README.md) · [Previous](08-the-same-10-images.md) · [Next](10-brand-consistency-across-channels.md)

**Lecture source:** Nina Harris, *Brand Trust*. Chapter adaptation; worked examples are teaching examples unless noted.

## The checkmark that kept its shape

For years, Twitter’s blue checkmark indicated that a notable account had passed the platform’s authenticity checks. It did not verify the facts in the account’s posts. The check went to government bodies, companies, public figures, and journalists, and its whole purpose was to prevent impersonation. People learned what it meant the way people learn most signals, by experience. You saw the check, you relied on it, and it held.

In November 2022, Twitter (now X) began awarding the same blue check through its $8 monthly subscription without requiring the previous verification process. The checkmark looked exactly the same.

On November 10, 2022, an account displaying the name "Eli Lilly and Company," with a handle that swapped a capital *I* in for one of the lowercase *l*s, posted: "We are excited to announce insulin is free now." It carried the blue check. Eli Lilly, which sells insulin, apologized from its real account for the misleading message. The next day, Twitter paused new sign-ups for the subscription while it dealt with impersonation. Eli Lilly's share price fell that Friday, although how much of the drop the tweet actually caused isn't clear.

Look at what happened mechanically. Nothing about the badge changed. What changed was the process behind it. Readers had built up years of experience teaching them that *check means verified identity*, and that learning carried over, automatically, to a symbol whose meaning had been swapped underneath it. The badge kept making a claim that its new process couldn't support.

That's the subject of this chapter. A trust signal is a claim about a process. It borrows its credibility from that process's track record. When the process changes and the signal doesn't, the signal misleads people even if nobody meant it to. A designer's job is to make claims whose processes stand behind them, and to let readers see enough of those processes to know when to rely on them and when to check.

## Trust is earned in the experience

The lecture distinguishes three signals: **competence**, **consistency**, and **transparency**. Competence means delivering what was promised. Consistency means a person can rely on that behavior across encounters. Transparency means being candid about the process, its limits, and what happened when things went wrong. A page can look polished and still fail all three. A caveat can build confidence when a person can also see a dependable process behind it.

Before taking those apart, it helps to be precise about what trust is, because the everyday word is mushy. Roger Mayer, James Davis, and David Schoorman's 1995 model of organizational trust, one of the most widely cited in the field, defines trust as a willingness to be vulnerable to another party's actions, based on an expectation that they'll do something important to you, regardless of whether you can monitor them.

The last clause is the one to underline. If you could check everything a brand did, you wouldn't need to trust it; you'd just check. Trust is what you use in place of checking. That makes it a *prediction under uncertainty*: given what I've seen so far, how likely is this thing to come through on what matters to me, in the places I can't see?

Every encounter is a piece of evidence that updates that prediction. And that explains the line about polish. A polished page is evidence, but weak evidence, because polish is cheap to produce and says almost nothing about delivery. A beautiful landing page is compatible with a product that works and with one that doesn't. The evidence that moves the prediction is the evidence that would look different if the brand were unreliable: what happens when you actually use the thing, and especially what happens when it fails.

## Three signals, and what each is evidence of

Each of the three signals answers a different question in the reader's prediction.

**Competence** answers: *does it do what it said?* Notice the shape of that question. Competence is measured against the promise, so the promise sets the bar. Two services can produce identical work, and the one that promised less will be judged more competent, because it kept its word. This means the first design decision about competence isn't about the work at all. It's about the claim. An overstated claim turns good work into a broken promise.

**Consistency** answers: *will it do that again?* A reader can only rely on what repeats. One excellent experience is an anecdote. And here's a subtlety that matters more than it first appears: the *spread* of experiences matters as much as the average. Imagine a tool that's excellent nine times out of ten and silently wrong the tenth. On average it's very good. But the reader can't tell, in the moment, whether this is one of the nine or the one, so every result needs checking, and the tool's value collapses toward zero. A slightly less impressive tool that is reliably good may be worth far more.

**Transparency** answers: *can I see why it works, and where it doesn't?* This one is different in kind from the other two. Competence and consistency are about the work; transparency is about the reader's view *into* the work. Its value is that it makes the other two checkable. When a reader can see the process, they can predict when the process will hold and when it won't, without waiting to be burned.

### How this model compares with others

The three-signal model isn't the only one, and putting it next to two well-known models shows what it optimizes for.

Mayer, Davis, and Schoorman separate *trust* (the willingness to be vulnerable) from *trustworthiness* (the qualities of the party being trusted), and they name three qualities: **ability**, **benevolence**, and **integrity**. Benevolence is the trustor's sense that the trustee has their interests at heart; integrity is the sense that the trustee holds to principles the trustor finds acceptable. Work on trust in automation later adapted those three into **performance** (what the system does), **process** (how it operates), and **purpose** (why it was built).

| Three-signal model | Mayer, Davis & Schoorman (1995) | Trust in automation (Lee & See, 2004) |
|---|---|---|
| Competence | Ability | Performance |
| Consistency | Partly integrity; partly ability over time | Performance over time |
| Transparency | Partly integrity | Process |
| *(no direct equivalent)* | Benevolence | Purpose |

The mapping is approximate, and the interesting row is the last one. All three signals are things you can observe on a surface: you can see whether a promise was kept, whether behavior repeats, whether the process is visible. What none of them directly asks is whose interests the design serves. A cancellation flow can be competent (it works), consistent (it always works the same way), and transparent (every step is labeled) while being built to wear you down until you give up. Readers notice that, and it costs trust.

So here's an addition of my own to the lecture's three signals. When you audit a surface, ask a fourth question: *whose interest does this choice serve?* It's harder to see on any single screen than the other three, which may be why frameworks built around observable signals tend to leave it out. Readers infer it anyway, from what a design emphasizes, buries, or makes hard.

## Calibrated trust, not maximum trust

Here's the idea that reorganizes everything else in this chapter. The goal isn't to make people trust you as much as possible. The goal is to make their trust *accurate*.

John Lee and Katrina See's 2004 review, "Trust in Automation: Designing for Appropriate Reliance," argued that automation often fails not because it's bad but because people rely on it inappropriately. They define trust as the attitude that an agent will help achieve your goals in a situation of uncertainty and vulnerability, and they build their argument around a term every designer of AI products should know: **calibration**, the match between how much people trust a system and what the system can actually do.

Miscalibration runs in two directions. **Overtrust** leads to misuse: people rely on the system where it can't deliver, get hurt, and then often swing to the opposite extreme. **Undertrust** leads to disuse: people double-check everything or abandon a tool that would have helped them. Both are failures. A brand that maximizes trust is aiming for overtrust on purpose, and the bill arrives the first time a reader relies on it in a place it can't hold.

<!-- → [CHART: calibration plot — x-axis "what the product can actually do" (capability), y-axis "how much readers rely on it" (trust). Diagonal line labeled "calibrated." Region above the diagonal shaded and labeled "overtrust → misuse"; region below labeled "undertrust → disuse." Plot three hypothetical points: a broad "verified" claim (above the line), a narrowed claim with visible evidence (on the line), an unexplained cautious tool (below). Student should see that "more trust" is not the direction of improvement; "closer to the line" is.] -->

### Why a caveat can raise confidence

This reframing explains the most counterintuitive line in this chapter's opening: a caveat can build confidence when a person can also see a dependable process behind it.

Two lines of research point the same way. In 1966, Elliot Aronson, Ben Willerman, and Joanne Floyd played 48 male college students a recording of a quiz-show candidate. In some versions the candidate was highly capable, answering 92 percent of the questions correctly; in others he was average, at 30 percent. In some recordings he then spilled a cup of coffee on himself. The blunder made the capable candidate *more* attractive to listeners and the average candidate less so. The mistake helped only when competence was already visible.

In 1993, Kipling Williams, Martin Bourgeois, and Robert Croyle tested a courtroom tactic called **stealing thunder**: revealing damaging information about your own side before the opposition does. In two simulated trials, stealing thunder significantly reduced the impact of the negative information, and their analysis suggested it worked by raising the revealer's credibility.

Notice that both effects come with conditions, and they're the same conditions that opening line names. The pratfall helped the capable candidate and hurt the average one. Stealing thunder works when you disclose *before* someone else does, as an act of candor rather than an admission under pressure. A caveat with nothing dependable behind it is just a confession.

In calibration terms, the mechanism is straightforward. A caveat draws the boundary of a claim. Before it, the reader has to guess where the claim stops holding, and a careful reader discounts the whole thing to be safe. After it, the reader knows where the edges are, so trust *inside* the boundary can go up. You trade a little apparent scope for a lot of usable reliability.

### When transparency isn't

There's one trap in the transparency signal worth seeing before you design anything. Disclosure isn't the same as transparency.

Jonathan Obar and Anne Oeldorf-Hirsch tested this with 543 university students who were invited to join a fictional social network. Most of them, 74 percent, skipped the privacy policy entirely using a quick-join option. Those who opened it averaged 73 seconds on a document that, at typical adult reading speeds, should have taken around half an hour. And 98 percent missed the "gotcha" clauses the researchers had planted in the terms, including one about sharing data with the NSA and one assigning the user's first-born child to the company as payment.

Every word of that disclosure was available. None of it was transparent, because none of it was placed where the decision happened or sized for a person to read. Transparency is a property of what the reader actually sees, at the moment they rely on it. That's why the worked example later puts the evidence *next to the claim*, not in a linked policy.

## Compare three surfaces from the same project

Compare three surfaces from the same project: its homepage, its demo, and what it outputs when something fails. Look for the same promise carried through in words and action.

Each surface is a different kind of evidence. The **homepage** is the promise, the most rehearsed thing the brand says. The **demo** is a performance, and it's worth being precise about what kind: a demo is a sample the brand chose, which is the opposite of a random sample. It shows you what the product does on its best day. The **failure output** is the least rehearsed, which is exactly why it's the most informative. In Week 03 you saw that the recovery moment reveals character because it forces a choice between motives. Here it reveals trustworthiness, because it shows whether the promise still holds when the product can't deliver. Jakob Nielsen's widely used usability heuristics include helping users recognize, diagnose, and recover from errors. Read through the trust lens, that heuristic is a transparency requirement for the moment a reader most needs one.

Color and typography can support recognition, but a blue palette is not evidence of competence. Week 06 showed that color associations are partly shared across cultures and partly local, which is reason enough to test how a design cue reads to this audience rather than relying on a universal color-to-emotion rule. But there's a deeper point here. Even if blue reliably read as "calm and dependable" to everyone, that reading would be a *feeling about the cue*, not evidence about the product. A palette that borrows the look of trustworthy institutions works a lot like the post-2022 checkmark: a familiar signal detached from the process that earned it.

Here's what one promise looks like when it breaks across the three surfaces. The service is hypothetical; it produces records-check reports, and it's the same service the next worked example repairs.

| Surface | What it says | What a reader learns |
|---|---|---|
| Homepage | "Verified reports in minutes." | The promise: complete, confirmed, fast. |
| Demo | A flawless report on a hand-picked case. | The product can work, on a case the brand chose. |
| Failure output | One source timed out. The report still shows "Verified" and lists no issues. | The promise doesn't survive contact with failure. Every past "Verified" is now in doubt. |

That last row does damage beyond the one report. Once a reader learns that "Verified" can appear when a source wasn't checked, the word stops carrying information on every report, including the good ones. One inconsistent surface spends the trust the other two earned.

## Worked example: an evidence summary

**Worked example (teaching example; the service is hypothetical).**

*The problem.* A service claims its reports are "verified." Visitors see a polished summary, but it offers no source and turns partial coverage into a definitive answer. Repair the claim.

*What's given.* The service checks each subject against four record sources, which I'll call A through D. On the report in question, sources A, B, and C responded; source D was unavailable. The summary displays a large "Verified" badge and the line "No issues found."

*Step 1: write down what a new reader expects.* Read "Verified" the way a newcomer would. They'll expect that every relevant record was checked, that the result is correct, and probably that someone or something confirmed it. "No issues found" reads as "there are no issues."

*Step 2: write down what the work can actually show.* Three of four sources were checked, on a specific date. Source D wasn't checked at all. Nothing in the process involves a second confirmation.

*Step 3: name the discrepancy.* "Verified" claims completeness; the work shows three-quarters of the sources. And "No issues found" hides a second, worse problem: it merges two different situations, *we looked and found nothing* and *we couldn't look*. For source D, the absence of findings is not evidence of absence. It's the absence of evidence.

*Step 4: give the person a narrower claim.* Say which records were checked, as of what date, and which were unavailable.

| Version | Claim |
|---|---|
| Broad (original) | **Verified.** No issues found. |
| Narrowed | Checked against 3 of 4 record sources on [date]. No issues found in sources A–C. Source D was unavailable, so its records aren't included. |
| Narrowed, with evidence | As above, plus one traceable item next to the relevant claim: "Business registration found in Source B, record retrieved [date] · View record." |

*Step 5: put one piece of evidence where the claim is.* Show one traceable piece of evidence near the relevant claim, not in a separate methodology page. That placement is the lesson from the privacy-policy study: evidence counts only if it's in front of the reader when they decide to rely on the claim. One item is enough to establish that the claims are traceable. A reader who can follow one claim to its record can reasonably extend some trust to the claims they didn't check.

*Step 6: design the failure state.* In an empty or error state, say what did not happen and how to proceed. For source D, compare:

> **Before:** No issues found.
>
> **After:** We couldn't reach Source D, so nothing in this report was checked against it. You can rerun the check later, or download this report marked as partial.

The "after" message does three things the "before" message can't: it states what didn't happen, it keeps the reader from mistaking a gap for a clean result, and it gives a next step.

*Check.* Ask the second reader's question: what would a reader rely on now, and what would they still want to check? With the narrowed version, they can rely on sources A through C, they know exactly what's missing, and they know how to get it. The claim got smaller and the reader's usable trust got larger. That's calibration.

*The general lesson.* Narrow the claim to what the process supports, put one piece of evidence next to it, and never let "we couldn't check" display as "nothing there."

### Worked example: auditing a confidence claim

Some claims come with numbers, and numbers are the easiest claims to audit. That's a reason to prefer them.

*The problem (hypothetical data).* The same service's website states that its reports are "95% accurate." You pull 20 reports at random and check each one against the original records. Sixteen hold up: 80 percent. Is the 95 percent claim still plausible, or did you just get an unlucky batch?

*What's given.* A claimed accuracy $p = 0.95$, a sample of $n = 20$, and an observed count of $k = 16$ accurate reports.

*The reasoning.* If the claim were true and each report were independently accurate with probability 0.95, the number of accurate reports in a sample of 20 would follow a binomial distribution. The probability of exactly $i$ accurate reports is

$$P(X = i) = \binom{n}{i}\, p^{\,i}\,(1-p)^{\,n-i}$$

where $\binom{n}{i}$ counts the ways to choose which $i$ of the $n$ reports are the accurate ones. You want the probability of a result at least as bad as yours, $P(X \le 16)$. Adding up seventeen terms is tedious, so compute the complement instead, the four results *better* than yours:

$$P(X = 20) = 0.95^{20} \approx 0.3585$$
$$P(X = 19) = 20 \times 0.95^{19} \times 0.05 \approx 0.3774$$
$$P(X = 18) = 190 \times 0.95^{18} \times 0.05^2 \approx 0.1887$$
$$P(X = 17) = 1140 \times 0.95^{17} \times 0.05^3 \approx 0.0596$$

These sum to about 0.9841. So:

$$P(X \le 16) \approx 1 - 0.9841 = 0.0159$$

*Interpret.* If the reports really were 95 percent accurate, a random audit of 20 would turn up 16 or fewer accurate reports only about 1.6 percent of the time. That is evidence against the 95% claim under the audit assumptions. It is not the probability that the claim is true.

*Check the fragility.* Suppose one more report had held up, 17 of 20. Then $P(X \le 17) \approx 0.0159 + 0.0596 = 0.0755$, about 7.5 percent. That's still unusual, but nowhere near as damning. A single report moved the verdict from "very surprising" to "somewhat unusual." Twenty reports is a small audit, and the honest conclusion from a small audit is stated with its uncertainty.

![Probabilities for a 20-report audit if true accuracy is 95%](figures/week-09-accuracy-audit.svg)

*Figure 1. One additional accurate report moves the lower-tail probability from 1.6% to 7.5%. This shows how sensitive a 20-report audit can be.*

*Notice the random sample.* The binomial calculation assumes independently drawn reports from the population the claim covers, all scored by the same predefined rule. For a large population, a simple random sample without replacement can approximate that model. Audit the service's demo cases instead and you'd be sampling its best days, which would tell you nothing about the 95 percent claim. This is the demo surface again, seen through statistics.

*The general lesson.* A numerical claim is a promise you can test. Make the claims you'd be willing to have audited, and when you audit someone else's, compute how surprising your result would be if their claim were true.

## Your own claim

This week ends with a procedure for your own work. Here it is in steps:

1. Choose a claim in your own project.
2. Write down what a new reader would expect after seeing it.
3. Write down what the work can actually show.
4. Write down the discrepancy between the two.
5. Replace the broad claim or improve the artifact.
6. Ask a second reader what they would rely on now and what they would still want to check.

Step 5 offers two directions, and which one you choose reveals your priorities. Narrowing the claim is fast and honest, and it's usually right when a deadline is close. Improving the artifact, so that the broad claim becomes true, is slower and sometimes impossible, but it's the only direction that makes the product better rather than just the description. A team that always narrows and never improves ends up with an accurate description of a product nobody needs. A team that always plans to improve and never narrows ships claims its product can't support in the meantime. Doing both, in that order, is usually the honest path: narrow now, improve, then widen the claim when the work can carry it.

## What would change my mind

I've argued that calibrated trust beats maximal trust. Here's where that argument is weakest.

Calibration pays off over repeated encounters, because each accurate claim makes the next one more believable. A brand that gets only one encounter with each reader, such as a one-time purchase in a crowded market, faces a real incentive to overclaim: the broad "Verified" may win the comparison against "Checked 3 of 4 sources," and the reader may never return to discover the difference. Here's the evidence that would change my mind: readers shown narrowed claims relying on the product less, *and* suffering no fewer bad outcomes from misplaced reliance, across repeated use. If narrowing cost reliance without reducing harm, I'd be defending honesty purely as ethics, not as design. I'd still defend it, but I'd have to stop claiming it was also good strategy. `[HYPOTHESIS]`

The caveat research also deserves a caution. The original pratfall study involved 48 male students and a single recorded blunder, and later research has found the effect depends on factors such as the severity of the mistake and the observer's own characteristics. Treat "a caveat builds confidence" as conditional on visible competence, not as a rule you can apply to anything. `[contested]`

And the fourth question, *whose interest does this serve?*, is my addition, not one of the lecture's three signals. I think it belongs there. You should judge whether it earns its place.

Next week takes up brand consistency across channels, which is this chapter's second signal at scale: the same promise, kept across every place a reader meets you.

## From lecture to lab

In the [Week 9 Madison lab](../../../labs/09-trust-human-intervention.md), compare two signals that can look alike: an automatic check passed, and a person approved the run. Each signal should lead the reader to a different conclusion. The lecture exercises are in the lab.

## Sources and further reading

- Nina Harris, *Brand Trust*. Course lecture deck.
- [Contemporaneous reporting on the November 2022 Twitter verification launch](https://www.washingtonpost.com/technology/2022/11/11/twitter-fake-verified-accounts/).
- Mayer, Davis, and Schoorman (1995), [*An Integrative Model of Organizational Trust*](https://journals.aom.org/doi/10.5465/amr.1995.9508080335).
- Lee and See (2004), [*Trust in Automation: Designing for Appropriate Reliance*](https://journals.sagepub.com/doi/10.1518/hfes.46.1.50_30392).
- Aronson, Willerman, and Floyd (1966), [*The Effect of a Pratfall on Increasing Interpersonal Attractiveness*](https://link.springer.com/article/10.3758/BF03342263).
- Williams, Bourgeois, and Croyle (1993), [*The Effects of Stealing Thunder in Criminal and Civil Trials*](https://scholarscommons.fgcu.edu/esploro/outputs/journalArticle/The-Effects-of-Stealing-Thunder-in/99383431756106570).
- Obar and Oeldorf-Hirsch (2020), [*The Biggest Lie on the Internet*](https://doi.org/10.1080/1369118X.2018.1486870).


## Separate class materials

[Existing lab slides](../../../spring-2027/part-b/week-09-designing-for-trust-without-borrowing-it-neu.html) · [Lab handout](../../../spring-2027/handouts/09.html)
