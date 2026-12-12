# Week 11 · Copyright and asset provenance
*Permission belongs to a use, not to a file.*

[Design lecture chapters](README.md) · [Previous](10-brand-consistency-across-channels.md) · [Next](12-personal-branding-and-the-portfolio-story.md)

**Lecture source:** Nina Harris, *Copyright Basics for Brand Builders*. Chapter adaptation; worked examples are teaching examples unless noted.

## A license for one use

In 1981, the photographer Lynn Goldsmith took a black-and-white portrait of Prince, then not yet famous. In 1984, after Prince had become a star, *Vanity Fair* licensed that photograph from her as an "artist reference" for an illustration. The terms were narrow: a one-time use, a $400 fee, credit to Goldsmith, and a license that stated no other usage rights were granted. The magazine gave the photo to Andy Warhol, who made a purple silkscreen portrait for the November 1984 issue.

Warhol didn't stop at one. From the same photograph he made sixteen works, known as the Prince Series. After he died in 1987, they passed to the Andy Warhol Foundation.

In 2016, Prince died. Condé Nast, *Vanity Fair*'s parent company, wanted a cover for a commemorative issue. The Foundation licensed it one of the series, *Orange Prince*, for $10,000. Goldsmith received no fee and no credit. She objected, the dispute went to court, and it eventually reached the Supreme Court.

On May 18, 2023, the Court ruled 7–2 against the Foundation on the question in front of it. Writing for the majority, Justice Sonia Sotomayor held that the purpose and character of the 2016 commercial licensing did not favor the Foundation's fair-use defense. One reason stood out: both the 1984 and 2016 publications were portraits of Prince used in magazines to illustrate stories about Prince. The new use served the same purpose as the original photograph, in the same market where Goldsmith licensed her own work.

Strip away the famous names and look at the mechanism. A permission existed. It was real, it was paid for, and it was documented. But it was a permission for *one use*: a single illustration in 1984. Thirty-two years later, a different party used a work built on the same photograph for a new use, a new cover in a new issue, and the old permission didn't reach it. Nobody had to steal anything for the question to come back. It came back because the use changed.

That's the idea this chapter is built on. Permission belongs to a use, not to a file. Every time an asset moves into a new context, the question of what permits it gets asked again, whether or not anyone on your team asks it.

## Moving from a classroom draft to a public artifact

A draft shared with an instructor and a portfolio published on the web are different uses. Nina's lecture makes the transition concrete by looking at the images, clips, and music people bring into design work.

To see why the transition matters, you need one piece of machinery: what copyright gives an author by default.

In the United States, copyright attaches automatically when an original work is fixed in a tangible form: when the photo is taken, the track recorded, the illustration saved. No registration and no © symbol is required for the copyright to exist. And the copyright owner holds a bundle of exclusive rights, including the rights to reproduce the work, to make adaptations of it, to distribute copies, and to display or perform it publicly.

Put those two facts together and you get the most important practical consequence in this chapter. **The default is that you may not.** A photo you found on the open web is not "public" in the legal sense just because it's publicly visible. Unless something gives you permission, the reproduction, adaptation, and public display that a portfolio involves belong to someone else. So the useful question is never "is there a reason I can't use this?" It's "what, specifically, lets me use it here?"

Now look at what changes when a classroom draft becomes a public artifact. The audience goes from one instructor to anyone. The copy goes from a private submission to a public, persistent, copyable page. The purpose can shift too: a portfolio exists partly to advance your career, which is a different purpose from completing an assignment. US fair-use law, which courts apply by weighing four factors, names "nonprofit educational purposes" in the first factor, about the purpose and character of the use. That consideration is part of a balancing test, not an automatic pass, and the balance can shift when the same asset moves from a classroom submission to a public, career-facing page. Warhol's case shows how much weight the *purpose of the specific use* can carry.

One more piece of honesty about scope. Copyright law differs across countries. Several, including the UK and Canada, use a different doctrine called fair dealing, which permits copying only for listed purposes, and the details matter. This chapter describes the US framework in general terms because that's where this course is taught, and it teaches a design review practice, not legal advice. Your audience, and your hosting, may be elsewhere, and when a real release depends on a hard question, the right move is to ask someone qualified to answer it.

## Picking an asset means inheriting obligations

Picking an asset is also choosing what rights, obligations, and uncertainty the rest of the team inherits. A visual that fits perfectly can be a poor design choice if nobody can show that it is usable in the intended release.

If you write software, you already know this pattern. When you add a package to a project, you inherit its license along with its code. A permissive license may ask only for a notice. A copyleft license may require you to release your own code under the same terms. And a package with *no* license is the dangerous one: you can read the code, but nothing grants you the right to ship it. Experienced engineers check a dependency's license before they build on it, because swapping out a dependency late is expensive.

Media assets are dependencies in exactly this sense. A photo carries its license the way a package does: its attribution requirements, its restrictions on modification or commercial use, and sometimes rights that belong to other people entirely, such as the person pictured in it. And an asset with no documented basis is the equivalent of an unlicensed package. It might be fine. You just can't show it.

The cost structure is the same too. Here's a way to reason about it, with numbers invented purely for illustration. Suppose replacing an uncertain music track now, before release, takes 2 hours. Suppose replacing it after release, after a claim or takedown, means re-editing, re-exporting, re-uploading, and explaining a broken link, about 40 hours. Call the probability that the uncertain track causes a problem $p$. Replacing now is the better bet whenever the expected cost of waiting exceeds the cost of acting:

$$p \times C_{\text{later}} > C_{\text{now}} \quad\Longleftrightarrow\quad p > \frac{C_{\text{now}}}{C_{\text{later}}} = \frac{2}{40} = 0.05$$

You almost never know $p$. But you don't need to know it precisely. You only need to judge whether it's above the breakeven, and when replacement is cheap and late discovery is expensive, the breakeven is low. That asymmetry is why provenance work belongs early in the design process, not in the week before launch.

## Four questions before publication

Before publication, separate four questions. Each one catches a different failure, and evidence that answers one doesn't answer the others.

**1. Where did this come from?** Keep the creator, original source, and version. The mechanism worth understanding here is that copies lose their history. Every repost, screenshot, and re-upload can strip the original credit and metadata, so the page where you *found* an image is often not the page where it *originated*. A reverse image search can help you trace an image back toward its first appearance. Version matters because creators update files, and licenses can be attached to a specific release.

**2. What permits this use?** Record the explicit license, written permission, or other reviewed basis. An old legal maxim captures the mechanism: *nemo dat quod non habet*, no one gives what they don't have. Permission is only as good as the giver's rights. A wallpaper site that says "free to use" about a photo it doesn't own has given you nothing, however sincerely it meant it. "Other reviewed basis" covers cases like a public-domain work or a fair-use judgment, and the word *reviewed* matters: fair use is decided by weighing factors after the fact, so it's an argument someone qualified has evaluated, not a status you can look up.

**3. What conditions apply?** Check attribution, modification, redistribution, and whether the intended context is covered. Conditions are where well-meaning teams fail most often, because they found a real license and stopped reading. Take Creative Commons, the most common family of open licenses. Licenses with the NonCommercial (NC) element forbid uses "primarily intended for or directed towards commercial advantage or monetary compensation," and Creative Commons describes that definition as intentionally flexible. Is a portfolio that exists to help you get hired a commercial use? Reasonable people can read it differently, which makes it a "needs review" case, not a cleared one. Current Creative Commons NoDerivatives licenses generally do not let you share adapted material under the license. Whether a particular crop, recoloring, or composite counts as an adaptation depends on the edit and applicable law. Stock licenses can carry restrictions such as editorial-only use. And attribution has a recommended shape: Creative Commons' guidance is to credit the title, author, source, and license.

**4. Can someone replay the decision?** Keep dated evidence; a reposted image, search result, or generic generator terms alone may not answer the question. "Replay" is the right word. Someone who wasn't in the room, perhaps you in eighteen months, should be able to reconstruct why the team believed this use was permitted. That means a dated copy of the license page or permission email, because terms change and pages disappear, along with the license version, the URL, and who made the call.

| Question | What to record | What doesn't count on its own |
|---|---|---|
| Where did it come from? | Creator, original source URL, version or date | The page or feed where you happened to find it |
| What permits this use? | License name and version, written permission, or a reviewed basis | "It was free," "everyone uses it," "I gave credit" |
| What conditions apply? | Attribution text, modification limits, commercial limits, context limits | The license badge without its terms |
| Can someone replay it? | Dated copy of terms or permission, who decided, when | Memory; a link that may change |

![Example provenance card showing origin, permission, conditions, and the decision for a portfolio photo](figures/week-11-asset-provenance-card.svg)

*Figure 1. The fictional photo is cleared for the portfolio and PDF. A paid client deck is outside that decision and needs a separate review.*

### What provenance standards can and can't do

There's an industry effort to make the first and fourth questions easier. The Coalition for Content Provenance and Authenticity (C2PA), founded in 2021 by Adobe, Arm, the BBC, Intel, Microsoft, and Truepic, publishes an open standard for **Content Credentials**: tamper-evident, cryptographically signed metadata that records where a piece of media came from and how it was edited, including references to the "ingredient" assets it was composed from.

That's useful, and you should know it exists. But notice which questions it answers. A Content Credential can tell you an image was made in a particular tool by a particular account and edited in particular ways. It does not, by itself, tell you what permits *your* use, or what conditions apply. And like other metadata, it can be stripped when files are re-saved or re-uploaded. Provenance records history. Permission is a separate question.

## Generated assets: three questions, not one

Generated images and audio deserve their own section, because they're where the most confident mistakes happen. This week's worked example puts it precisely: the generated illustration needs a record of the service, applicable terms, and relevant input assets; a usage term does not by itself establish copyright ownership or clear third-party rights.

That sentence contains three separate questions, and the trouble starts when people collapse them into one.

**The terms question: what does the service's contract say?** Terms of service are a contract between you and the company. Here’s how OpenAI’s U.S. consumer terms, effective January 1, 2026, handle output. Business and regional terms may differ. As between you and OpenAI, and to the extent permitted by applicable law, you own the output, and the company assigns you whatever rights it has in that output, "if any." The same terms note that output may not be unique: other users may receive similar output.

Read those qualifiers slowly. "To the extent permitted by applicable law" and "if any" are the company telling you, accurately, that it can only hand over what it has. That's *nemo dat* again.

**The copyright question: what does the law grant?** In January 2025, the US Copyright Office published its report on the copyrightability of AI-generated outputs. It concluded that such outputs can be protected only where a human author has determined sufficient expressive elements, and that, given current technology, prompts alone don't give users enough control to make them the authors. Using AI to assist, or including AI-generated material in a larger human-made work, doesn't by itself bar protection for the human contributions. In the courts, the D.C. Circuit affirmed the human-authorship requirement in *Thaler v. Perlmutter* in 2025, and on March 2, 2026, the Supreme Court declined to hear the case, leaving that ruling in place.

So a terms-of-service assignment and a copyright are different things. The contract can give you whatever the company holds. It can't create a copyright the law doesn't recognize. For a purely prompted image, there may be little or no copyright to own. That doesn't mean you can't *use* the image. It means you may not be able to stop others from using it, which matters if it's going to be your logo.

**The third-party question: does anyone else have rights in it?** A generated image can resemble a protected character, include a recognizable trademark, or depict a real person whose likeness carries its own rights. If you uploaded a reference image you didn't own, that input is an asset with its own four questions. None of the service's terms can waive rights that belong to people who never signed them.

| Question | What answers it | What it can't answer |
|---|---|---|
| Terms: what may I do under the contract? | The service's terms, dated and versioned | Whether a copyright exists; others' rights |
| Copyright: what does the law protect? | Your human contributions; current law and guidance | What the contract permits |
| Third parties: who else has rights? | Checking resemblance, marks, likenesses, inputs | Anything in the service's terms |

For a design review, that translates into a record: the service and model used, the date, a dated copy of the terms in force, the prompts, any input assets with their own provenance, and a description of what you changed by hand. The last item matters because your own selection, arrangement, and modification are the parts most likely to be yours.

## Worked example: the same demo, three assets

**Worked example (teaching example; the demo and its assets are hypothetical).**

*The problem.* A portfolio demo uses a photo from a blog, a generated illustration, and music labeled "free." The demo is moving from a class critique to a public portfolio page. Decide what happens to each asset.

*Asset 1: the photo from a blog.* Run the four questions.

Where did it come from? The blog is where it was *found*. The blog link helps identify where the photo was found but does not grant reuse. A reverse image search might lead to the photographer's own site or a stock library, or it might not.

What permits this use? Nothing yet. The blog didn't offer a license, and even if it had, *nemo dat*: the blogger may not own the photo.

Verdict: **replace**, unless tracing the photo leads to its creator and a license or written permission you can document. If you trace it to a stock library, that's progress, not clearance: you're now at question 3, checking the license's conditions against a portfolio use.

*Asset 2: the generated illustration.* Run the three-question split.

Terms: the student used a known service. Record which one, the date, the model if listed, and a dated copy of the terms. Copyright: the illustration was prompted with only minor edits, so under current US guidance there may be little copyright in it to own. That doesn't block using it in a demo. It's a reason not to make it the project's logo. Third parties: does it resemble a recognizable character or include a brand mark? Were any reference images uploaded, and where did they come from?

Verdict: **needs review** until the record is complete and the resemblance check is done. If both come back clean, it can move to **cleared for this use**, and "for this use" is doing real work: the record supports a demo illustration, not a trademark.

*Asset 3: the music labeled "free."* The music listing needs actual terms for the planned publication, not just the word "free." "Free" can mean free of charge but licensed, with attribution required. It can mean royalty-free, which generally removes recurring royalties for covered uses but does not tell you whether there is an upfront fee, what uses are permitted, or which rights the license covers. It can mean free for personal, non-public use only. Or it can mean nothing at all, posted by someone who doesn't hold the rights.

There's also a mechanism specific to music. A recorded song typically involves **two separate copyrights**: one in the musical work (the composition and lyrics) and one in the sound recording (the particular recorded performance). The US Copyright Office notes that licenses generally have to be obtained separately from the owners of each. A listing that clears the recording but says nothing about the composition, or the reverse, hasn't cleared the track.

Verdict: **needs review** if the listing links to real terms that you can save and check against a public portfolio; **replace** if it doesn't.

*Step 2: make versions for the uncertain ones.* For the uncertain ones, make versions with material you created or with a source whose terms you can document. That means shooting your own photo or using a documented stock image, and scoring the demo with a track you made or one from a library whose license you saved. Making the alternative *before* the verdict is final is a design move, not a legal one: it turns "replace" from a crisis into a swap.

*Step 3: keep the decision beside the asset.* Keep the decision beside the asset in your project records. Here's what that can look like as a small file stored next to each asset in the repository. Keep private permission correspondence in a restricted archive and reference it without publishing the message. All values are hypothetical.

```markdown
# demo-hero-photo.jpg — provenance

- Found at: [blog URL], 2027-02-03
- Original source: [photographer's site URL], traced by reverse image search
- Creator: [name]
- Basis for use: written permission by email, 2027-02-05 (saved as restricted permissions archive, record DEMO-01)
- Conditions: credit "Photo: [name]" adjacent to image; no cropping below 50% of frame
- Intended use covered: public portfolio page and PDF summary
- Decision: cleared for this use
- Decided by: [student], reviewed by [instructor], 2027-02-06
```

*Check.* Could someone who wasn't there replay the decision from this file alone? They can see where the photo came from, what permits it, what conditions apply, and where the evidence lives. If the photo later moved into a paid client deck, a new use, they'd also see that the record doesn't cover that use, and that the question has to be asked again. That's the Warhol lesson, built into a file.

*The general lesson.* Mark each asset cleared for this use, needs review, or replace. The middle category is the important one. It keeps uncertainty from being rounded up to "fine" or down to "forbidden," and it gives the team a list of exactly what still needs an answer.

This is a design review practice, not legal advice or a blanket ruling on any asset category.

## What would change my mind

The practice in this chapter costs time, and I should be honest about where that cost might not pay.

For low-stakes classroom work that never leaves the classroom, the full four-question record may be more ceremony than the risk deserves. The breakeven reasoning says the same thing: when $C_{\text{later}}$ is small because nothing is published, the case for early work weakens. I'd still teach the habit, because the transition to public is exactly when people forget to start it, but I'd accept a lighter record for drafts. Here's the evidence that would change my mind about the full practice: if students who keep these records end up publishing less of their own work, or replacing strong work out of overcaution, then the practice is producing fear instead of judgment, and the "needs review" category isn't doing its job.

The AI section is the part most likely to age. The Copyright Office's report reflects "current generally available technology" in its own framing, the courts have answered only the narrowest version of the authorship question, and service terms change on their own schedules. `[verify before relying]` Treat the specific statements about generated assets as a dated snapshot and check them against current sources whenever a real decision depends on them.

And one limit applies to the whole chapter: I'm describing how a design team can organize its evidence, not how a court would rule. The categories exist so that the hard cases reach someone qualified to decide them, with the evidence already gathered.

Next week turns to personal branding and the portfolio story, which is where most of these assets will finally be published, under your name.

## From lecture to lab

The [Week 11 Madison lab](../../../labs/11-operational-constraints.md) asks what someone else needs to reconstruct a result without exposing private work. Apply that test to an asset record: keep the public credit and the reviewed decision with the asset, but restrict access to private permission correspondence. The chapter exercises are in the lab.

## Sources and further reading

- Nina Harris, *Copyright Basics for Brand Builders*. Course lecture deck.
- U.S. Supreme Court, [*Andy Warhol Foundation v. Goldsmith*, opinion (2023)](https://www.supremecourt.gov/opinions/22pdf/21-869_87ad.pdf).
- U.S. Copyright Office, [Fair Use Index](https://www.copyright.gov/fair-use/) and [*Musical Compositions and Sound Recordings*](https://www.copyright.gov/circs/circ56a.pdf).
- Creative Commons, [license conditions](https://creativecommons.org/share-your-work/cclicenses/) and [attribution guidance](https://wiki.creativecommons.org/wiki/Recommended_practices_for_attribution).
- C2PA, [Content Credentials explainer](https://spec.c2pa.org/specifications/specifications/2.4/explainer/Explainer.html).
- U.S. Copyright Office, [*Copyright and Artificial Intelligence, Part 2: Copyrightability* (2025)](https://www.copyright.gov/ai/Copyright-and-Artificial-Intelligence-Part-2-Copyrightability-Report.pdf).
- U.S. Supreme Court, [March 2, 2026 order list, *Thaler v. Perlmutter*, No. 25-449](https://www.supremecourt.gov/orders/courtorders/030226zor_2d8f.pdf#page=3).
- OpenAI, [U.S. consumer Terms of Use, effective January 1, 2026](https://openai.com/policies/terms-of-use/).


## Separate class materials

[Existing lab slides](../../../spring-2027/part-b/week-11-copyright-awareness-and-asset-provenance-neu.html) · [Lab handout](../../../spring-2027/handouts/11.html)
