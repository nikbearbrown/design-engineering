# Week 10 · Brand consistency across channels
*Consistency isn't saying the same thing everywhere. It's keeping the same promise when you can't.*

[Design lecture chapters](README.md) · [Previous](09-brand-trust-and-credible-claims.md) · [Next](11-copyright-and-asset-provenance.md)

**Lecture source:** Nina Harris, *The Future of Brands in the Age of AI: Interbrand Best Global Brands 2026*. Chapter adaptation; worked examples are teaching examples unless noted.

## Three true sentences and one broken promise

Imagine a small research team releasing a citation checker. The tool reads a manuscript's reference list and confirms that each cited work exists and that its authors, title, and year match the published record. It does not check whether a cited work actually supports the sentence that cites it. The team tested it on 50 manuscripts, each seeded with one planted reference error, and it flagged 41 of them. Everything about this tool, and every sentence below, is invented for this chapter.

The team describes the release in three places.

> **Project page.** Checks that every reference in your manuscript exists and that its authors, title, and year match the published record. On our test set of 50 manuscripts with planted reference errors, it flagged 41. It does not check whether a source supports the claim you cite it for.
>
> **Demo slide.** Caught a fabricated reference in this draft in under ten seconds.
>
> **Short announcement.** Our new tool catches citation errors before you submit. Try it →

Here's the puzzle. Every one of those sentences is true. The tool does catch citation errors; it caught one in the demo; it flagged 41 of 50 in testing. Nobody lied. And yet one of these messages makes a promise the tool can't keep. Which one, and how, if every word is true?

It's the announcement. A researcher reading "catches citation errors" will reasonably take it to mean citation errors in general, including the kind that matters most to a reviewer: a source cited for something it doesn't say. That reader might skip their own check of whether their sources support their claims. The tool never promised to do that check. But the announcement didn't say it *wouldn't*, and that silence did the promising.

The philosopher Paul Grice described the mechanism in his work on conversation. Listeners assume a cooperative speaker is being as informative as the situation requires, so they treat what you *leave out* as information too. If you say "some of the tests passed," people hear "not all of them," because you'd have said "all" if you could. Run that in reverse: drop a limit, and readers hear that there isn't one.

So the meaning a reader takes from a message is what you wrote plus what they assume you would have written if things were otherwise. When a message gets shorter, it doesn't just lose words. It changes what the reader fills in. That's the problem this chapter is about. Every channel compresses your claim, and compression can quietly change the promise even when every remaining word is true.

## Decide what stays true when the channel changes

Nina's deck uses a constitution as a metaphor for brand. The point is to write down what the team will protect when its tools, surfaces, or constraints change. A brand guide can list typefaces and colors, but it leaves a harder decision unanswered: what should stay true when you have room for only one sentence, or when your strongest evidence is not yet available?

It's worth asking what a constitution does that a style guide doesn't, because the metaphor carries real design information. Four properties matter.

A constitution is **short** compared with the body of law that grows from it. It can't list every case, so it states commitments instead. A constitution states **what's protected, not what's produced**: it doesn't write laws, it constrains what laws can do. A constitution is **applied by people who weren't in the room**, in situations its authors never imagined. And it **gets interpreted and amended** through a process, rather than being silently rewritten by whoever holds the pen that day.

A brand guide, by contrast, is mostly a catalog of outputs: this blue, this typeface, this logo at this size. Week 06 argued for specifying those outputs so teammates don't improvise. This week's question sits one level up. When a new channel appears that the guide never anticipated, or when the channel is too small for the guide's rules to fit, what does the next designer protect?

There's a second reason the word "constitution" is apt in a course about branding and AI, and this connection is mine rather than the lecture's. In 2022, researchers at Anthropic published a method they called Constitutional AI, which trains an AI assistant to follow a short written list of principles instead of relying only on human labels for every case. They chose the term "constitutional" because the system's behavior was shaped by specifying a short list of principles. That's the same design problem a brand constitution solves: a short written text that has to guide behavior in situations nobody listed in advance. And increasingly, the "next designer" applying your brand to a new channel isn't a person. It's an AI tool asked to write the post, the slide, or the email. Principles written as decisions are what you can hand it.

## Principles you can decide with

Write a small set of principles as decisions you can make under pressure. "Be helpful" gives little guidance. "Show the source of a claim wherever the reader is expected to act on it" helps someone choose what to preserve in a short message.

Here's a test that makes the difference concrete. A principle is useful if it **decides cases**: given two candidate sentences, it tells you which one to use. Try "be helpful" on the citation checker's announcement. Is "catches citation errors" helpful? It's short, upbeat, and invites action, so arguably yes. Is "checks your references against the published record" more helpful? Also arguably yes. The principle can't choose, so it does no work. Now try "show the source of a claim wherever the reader is expected to act on it." The announcement asks the reader to act (try the tool, maybe skip a check), so it must carry a path to the evidence. The first version has none; a version with a link to the test results does. The principle picks a winner. That's what "a decision you can make under pressure" means.

### Rules, standards, and the triplet

Legal scholars have studied this design problem for decades under the name **rules versus standards**. A rule is precise and decided in advance: "the speed limit is 65." A standard is general and decided case by case: "drive at a reasonable speed." In his 1992 analysis, the legal economist Louis Kaplow laid out the core trade-off. Rules typically cost more to create, while standards cost more to interpret, both for people deciding how to act and for whoever judges their conduct afterward. Rules also misfire on cases their authors didn't foresee, catching situations they shouldn't and missing ones they should.

Brand principles face exactly this trade-off. A rule like "every post must include the sentence *It does not check whether a source supports the claim*" is easy to apply, and it breaks the first time a channel can't fit the sentence. A standard like "be honest about limits" adapts to anything and decides almost nothing.

Now look at this week's solution. Pair each principle with a forbidden move and with an example of an acceptable adaptation. That triplet is a clever hybrid. The principle is a standard: general enough to cover new channels. The forbidden move marks where the boundary sits on one side. The acceptable adaptation proves the principle permits change and shows how much. Together the two examples do what decided cases do for a legal standard: they show the next interpreter where the line runs, without trying to list every case in advance.

Here's what a small constitution for the citation checker could look like.

| Principle | Forbidden move | Acceptable adaptation |
|---|---|---|
| Show the source of a claim wherever the reader is expected to act on it. | Stating a result ("flagged 41 of 50") with no path to how it was measured. | In a short post, a direct link to the test results instead of the results themselves. |
| Never let a verb cover more than the evidence measured. | "Catches citation errors," when testing covered only existence and metadata errors. | "Checks your references against the published record," shortened from the full scope sentence. |
| Keep the limit wherever dropping it would change what the reader does. | Cutting "does not check whether sources support your claims" from a post aimed at people deciding whether to skip their own checking. | Cutting the test-set size from a post that links to it, if the reader's decision doesn't depend on the number. |

<!-- → [INFOGRAPHIC: the triplet as a boundary diagram — a horizontal band labeled with the principle; on the left edge, a red-marked example (the forbidden move) just outside the band; inside, two green-marked examples (acceptable adaptations) at different positions to show range. Student should see that two examples on opposite sides teach where a line runs better than the principle alone.] -->

Notice that the third row's acceptable adaptation is a judgment call. Would a reader act differently without "41 of 50"? Maybe; a skeptical reader might. That's not a flaw in the triplet. It's the triplet doing its job, putting the judgment in the open where a second designer can see it and argue with it.

There's a recent finding from AI research that parallels this, with the caveat that it concerns AI models, not brand teams. In a 2023 follow-up on Constitutional AI, Anthropic researchers found that a single very general principle, roughly "do what's best for humanity," got surprisingly far in shaping a model's behavior, while more detailed principles still gave finer control over specific kinds of harm. Their conclusion was that both general and specific principles have value. The triplet's structure takes the same position: a general principle for reach, specific examples for control.

## Consistency is not identical copy

Consistency is not identical copy; the reason people trust the promise must survive the change.

The tempting way to be consistent is to say exactly the same thing everywhere. It fails for a mechanical reason. Channels have different capacities. A project page can hold a methods section. A slide can hold one example and a sentence. A short announcement might hold twenty words before a platform truncates it. Pasting the project page into the announcement doesn't preserve the message. It hands the editing to the platform, which cuts at an arbitrary point, often right before the limit.

Here's an analogy from engineering that captures what to do instead. JPEG image compression makes files dramatically smaller by throwing information away, yet the pictures still look right. It works because the format is built around a model of the viewer: it discards fine detail the eye is less sensitive to and keeps the broad structure the eye relies on. Compression without that model, such as simply dropping every other row of pixels, wrecks the image at much smaller savings.

A brand constitution is the model of the reader that your compression needs. It says which parts of the claim the reader relies on, so those survive, and which parts are detail the reader can do without in this channel, so those can go or move behind a link. Consistency, then, isn't sameness of words. It's sameness of the *reconstructed promise*: what a reader of the short version would rely on should match what a reader of the long version would rely on, even if the short reader relies on less.

## The deletion test

The worked example's third row says not to drop the limit if doing so changes the claim. That instruction needs a procedure, because "changes the claim" is exactly the judgment that's hard to make under deadline. Here's one.

Take the longest version of the claim. For each phrase, delete it, and ask: *would a reader in this channel act differently without it?* If yes, the phrase is **load-bearing**. It must survive, either in words or, where the channel allows, as a direct link in the same view. If no, the phrase is **compressible**, and you can cut it or move it behind a link.

Run it on the project page's sentence.

| Phrase | Delete it. Would the reader act differently? | Verdict |
|---|---|---|
| "every reference… exists" | Yes. Without it, the reader doesn't know what the tool does at all. | Load-bearing |
| "authors, title, and year match the published record" | Probably not, if the reader still learns the tool checks references against the record. | Compressible to "against the published record" |
| "test set of 50… flagged 41" | Usually not for deciding to try it; possibly yes for a skeptic deciding how much to trust it. | Compressible with a link |
| "does not check whether a source supports the claim" | Yes. Without it, a reader may skip their own check of whether sources support their claims. | Load-bearing |

The test also explains why verb choice matters so much in short channels. Verbs carry scope. "Checks" names a process. "Flags" names a result handed to a human to review. "Catches" implies success. "Verifies" implies certainty. A reader running Grice's inference on "catches citation errors" hears success at a broad task; a reader of "checks your references" hears a process with a stated object. When a channel forces you to drop the limit sentence, a narrower verb is often the only scope you have left, so choose it deliberately.

## Worked example: a research-tool release

This week's example sets out what each channel may change and what must stay true.

| Channel | Adaptation | What must stay true |
|---|---|---|
| Project page | Show the full bounded example and methods. | Name what the tool checks and what it does not. |
| Demo slide | Tell one example and point to the complete evidence. | Do not generalize from one trial to all cases. |
| Short announcement | Lead with the audience's next action and link to the project. | Do not drop the limit if doing so changes the claim. |

Let's carry it through with the citation checker. (Teaching example; all copy and data are hypothetical.)

*The problem.* Use the same project claim on three surfaces. Ask a reader what the promise is on each, and whether they would act differently based on any version. If one version silently implies broader coverage, revise it.

*Step 1: check each surface against its row.* The project page passes: it names what the tool checks and what it doesn't. The announcement fails its row: "catches citation errors" drops the load-bearing limit and uses a verb broader than the evidence. The demo slide needs a closer look, because "do not generalize from one trial to all cases" sounds like common sense until you put numbers on it.

*Step 2: put a number on "one trial."* The demo shows one success. How much does one success tell you about how often the tool works? A tempting calculation uses the simple formula for a proportion's uncertainty, $\hat p \pm 1.96\sqrt{\hat p(1-\hat p)/n}$, where $\hat p$ is the observed success rate and $n$ the number of trials. With one success in one trial, $\hat p = 1$, the square root is zero, and the formula announces a success rate of exactly 100 percent with no uncertainty at all. That's absurd, and the absurdity is instructive: the simple formula breaks down at the extremes and with tiny samples.

A better tool is the **Wilson score interval**, introduced by the statistician Edwin B. Wilson in 1927. For $k$ successes in $n$ trials, with $\hat p = k/n$ and $z = 1.96$ for a 95 percent interval:

$$\frac{\hat p + \dfrac{z^2}{2n}}{1 + \dfrac{z^2}{n}} \;\pm\; \frac{z}{1 + \dfrac{z^2}{n}}\sqrt{\frac{\hat p(1-\hat p)}{n} + \frac{z^2}{4n^2}}$$

The first fraction is the interval's center: it starts from $\hat p$ and pulls it slightly toward one half, more strongly when $n$ is small. The second term is the half-width.

For the demo's single success ($k = 1$, $n = 1$), the interval runs from about **0.21 to 1.00**. That is the model-based interval if the demo is treated as one representative independent trial. A hand-picked success cannot establish the tool’s real-world success rate.

For the test set ($k = 41$, $n = 50$, so $\hat p = 0.82$): the center term is $(0.82 + 0.0384)/1.0768 \approx 0.797$, and the half-width is $(1.96/1.0768)\sqrt{0.00295 + 0.00038} \approx 1.820 \times 0.0578 \approx 0.105$. The interval runs from about **0.69 to 0.90**.

![The 1-of-1 demo has a Wilson interval of 21–100%, versus 69–90% for the 41-of-50 test](figures/week-10-wilson-intervals.svg)

*Figure 1. A single success leaves far more uncertainty than 41 successes in 50 trials. These ranges describe the hypothetical trials, not field accuracy.*

*Check against intuition.* One trial should pin down almost nothing, and fifty should pin down a fair amount but not everything. Both intervals match that. Also notice what even the better interval can't tell you: the 50 errors were *planted* by the team, so the interval only illustrates uncertainty under an independent-trial model for comparable errors. If the test cases were hand-picked or dependent, don’t claim nominal population coverage. That's part of "name what the tool checks."

So the demo slide's adaptation is correct as long as it does what its row says: tell the one example and point to the complete evidence. A slide that says "Caught a fabricated reference in this draft. Tested on 50 manuscripts: see results" keeps its story and its honesty. A slide that says "Never miss a bad reference again" has generalized from one trial to all cases.

*Step 3: revise the version that broadened.* The announcement needs a narrower verb, the load-bearing limit, and a path to the evidence, in roughly the space it had:

> **Before:** Our new tool catches citation errors before you submit. Try it →
>
> **After:** New: check that your references exist and match the published record. (It won't tell you whether a source supports your claim.) Results and methods →

*Step 4: ask readers.* Show each version to readers who don't know the project and ask the two questions from the problem statement: what is the promise, and would you act differently based on this version? The revision has worked when readers of the short version describe a narrower promise than readers of the long version, but not a *different* one, and when nobody says they'd skip a check the tool doesn't perform.

*Step 5: write the rule, not just the fix.* Then write the decision rule a second designer could use without needing your individual judgment on every sentence. For this tool, it might read:

> Before publishing on any channel: (1) Describe what the tool does with *checks*, *flags*, or *compares*, never *catches*, *verifies*, *ensures*, or *guarantees*. (2) If the channel states any result, the same view must contain or directly link to the test set and its size. (3) If a reader of this channel could plausibly skip their own checking because of our message, the sentence "It doesn't check whether a source supports your claim" appears in words, not only behind a link.

*Check the rule on a channel nobody planned for.* Try an email subject line. Rule 1 forces "Check your references against the published record." Rule 2 doesn't apply (no result stated). Rule 3 asks whether a subject line could make someone skip their own checking; probably not by itself, and the email body will carry the limit. The rule produced an answer without needing the original designer, which is the test it had to pass.

*The general lesson.* Each channel may change the form. The rule says what no channel may change, and it should be written so that someone else, or something else, can apply it.

## Why the rankings aren't the evidence

This lesson uses the lecture's brand idea, not the survey rankings as proof of a design decision. That restraint deserves an explanation, because rankings feel like evidence.

Interbrand's Best Global Brands report has been published since 2000. It estimates brand value from three components: the financial performance of the branded products, the role the brand plays in purchase decisions, and the brand's competitive strength. To be included at all, a brand needs, among other things, enough publicly available financial data, an expectation of positive economic profit over the longer term, and sufficient global awareness.

Now ask what that ranking could tell you about a design decision like "keep the limit in short channels." Almost nothing, for four reasons.

The ranking measures **outcomes of everything a company does**: products, pricing, distribution, decades of history. Any single design decision is buried inside. The inclusion criteria **select for brands that are already large and profitable**, so any habit common among listed brands might simply be common among large, profitable companies, whether or not it helped them. There's **no comparison**: the ranking never shows the same brand with and without the decision. And the **direction of causation** is open: a wealthy company can afford a large team that keeps channels consistent, so consistency might follow success rather than produce it.

Interbrand's own methodology page states that brands following its framework have outperformed their peers. Read that sentence the way Week 09 taught you to read any claim. What was compared to what? How were the brands chosen? Who measured the outcome, and who sells the framework? Those questions don't mean the claim is false. They mean the ranking can be context, telling you which brands are currently large, but the evidence for *your* channel rule has to come from *your* readers, in the test you just ran.

## What would change my mind

I've argued that a short constitution of principles, each anchored by a forbidden move and an acceptable adaptation, beats both vague values and long rulebooks. Here's where I'm least sure.

The first doubt concerns AI tools as the second designer. The Constitutional AI follow-up found that specific principles gave finer control than general ones over particular behaviors. If an AI tool given my three-principle constitution produced *more* silent broadening across channels than one given a long, explicit rulebook, I'd stop recommending short constitutions for agent-written copy and start recommending rulebooks, with all their brittleness. That's a testable comparison, and I don't know how it comes out. `[HYPOTHESIS]`

The second concerns the deletion test, which assumes readers act on the short version. If nearly everyone clicked through to the project page before acting, the announcement's omissions would matter less. But the reader who doesn't click is precisely the one the limit sentence protects, so I'd want evidence about *who* acts without clicking before I relaxed the rule.

The third is about designers themselves. The deletion test asks a designer to predict whether a reader would act differently, and people who know a project well are poor judges of what a newcomer will infer. That's why the worked example ends with real readers rather than the designer's own verdict. A deletion test run only in the designer's head is a guess.

Next week turns from the provenance of claims to the provenance of assets: where your images, type, and media came from, and what you're allowed to do with them.

## From lecture to lab

Use the [matched Madison lab](../../../labs/07-agentic-systems.md) to decide when a copied claim can advance with its evidence intact. The exercises are in that lab. The source handout and slides below keep their original Week 07 filenames.

## Sources and further reading

- Nina Harris, *The Future of Brands in the Age of AI: Interbrand Best Global Brands 2026*. Course lecture deck.
- Paul Grice (1975), *Logic and Conversation*, in *Syntax and Semantics*, vol. 3, pp. 41–58.
- Louis Kaplow (1992), [*Rules Versus Standards: An Economic Analysis*](https://scholarship.law.duke.edu/dlj/vol42/iss3/2/).
- Edwin B. Wilson (1927), [*Probable Inference, the Law of Succession, and Statistical Inference*](https://www.jstor.org/stable/2276774).
- Bai et al. (2022), [*Constitutional AI: Harmlessness from AI Feedback*](https://arxiv.org/abs/2212.08073).
- Anthropic (2023), [*Specific versus general principles for Constitutional AI*](https://www.anthropic.com/research/specific-versus-general-principles-for-constitutional-ai).
- Interbrand, [*Best Global Brands*](https://interbrand.com/best-global-brands/global/) and [methodology and criteria](https://interbrand.com/thinking/interbrand-best-global-brands-methodology/).


## Separate class materials

[Existing lab slides](../../../spring-2027/part-b/week-07-consistency-across-channels-neu.html) · [Lab handout](../../../spring-2027/handouts/07.html)
