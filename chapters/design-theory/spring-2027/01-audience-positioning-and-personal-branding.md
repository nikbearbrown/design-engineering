# Week 01 · Audience, positioning, and personal branding
*Nobody adopts a feature. They choose an outcome over what they already do.*

[Design lecture chapters](README.md) · [Next](02-brand-architecture.md)

**Lecture source:** Nina Harris, *Engineering to Business: Translating Technical Brilliance into Compelling Stories; Guy Kawasaki's Personal Branding Philosophy*. Chapter adaptation; worked examples are teaching examples unless noted.

## A person has to choose it

Sooner or later every engineer hits the same puzzle. You build something that works. The benchmark is good and the demo runs. You show it to the people it was built for, they nod, and they go back to what they were doing before. Nothing was wrong with the system. The problem was the sentence you used to introduce it.

A feature tells a reader what a system contains. An outcome tells them what they can do differently. Nina's lecture starts with that gap: a technical reviewer may want the benchmark, while a person deciding whether to adopt the tool needs to know what problem it solves, why an alternative falls short, and what they can trust. Both readers need evidence; they need it in a different order.

Why is the gap so hard to see from the inside? There's a lovely experiment on exactly this. In 1990, Elizabeth Newton, then a graduate student in psychology at Stanford, split people into two roles. Tappers picked a well-known song, such as "Happy Birthday," and knocked out its rhythm on a table. Listeners tried to name the song. Across 40 tapper–listener pairs and 120 trials, tappers estimated a 50 percent chance that their listener had guessed correctly. Listeners actually identified three tunes, or 2.5 percent. [Newton, Study I, Part I, Table 1](https://gwern.net/doc/psychology/cognitive-bias/illusion-of-depth/1990-newton.pdf#page=50).

The tappers weren't careless. While they tapped, they could hear the melody in their heads, and they couldn't switch it off. The listener heard only knocking. Chip and Dan Heath later used this study in *Made to Stick* as the cleanest picture of what they call the curse of knowledge: once you know something, it is very hard to imagine not knowing it.

*[Figure 01: The tapper and the listener](figures/01-audience-positioning.md#f01). Why do the two people hear different things?*

When you describe your own system, you are the tapper. You hear the architecture, the edge cases you fixed at two in the morning, the reason the retrieval step is clever. Your reader hears "retrieval system." This chapter is about writing the sentence the listener can actually hear, and then about doing the same thing for yourself.

By the end of the chapter you should be able to do four things. First, name the one person and the one decision your work serves, along with the alternative that person relies on today. Second, rewrite a feature claim as an outcome claim you can demonstrate. Third, run five tests on a positioning claim and say which one it fails and why. Fourth, start an evidence record for one thing you have built. That record is the raw material of a personal brand. You don't need any marketing background. You need one project, finished or in progress, that another person might use. If you don't have one yet, borrow the teaching example that runs through the chapter.

This comes in Week 01 for a reason. Every other week of the course asks you to build something: an interface, a component library, an agent with a contract and a log. Every one of those things will eventually have to be chosen by somebody who didn't build it. If you can't say what that person gets, the quality of the build won't save you.

## One person, one decision, one alternative

### The machinery

Start with one person, one decision, and the alternative they already use.

Each of those three phrases matters. "One person" doesn't mean a market, "users," or "researchers." It means somebody you could describe well enough to picture at a desk. "One decision" is the specific moment when that person could choose your work or pass on it. "The alternative they already use" is the part people skip: whatever the person does right now, today, to get the job done without you.

Why insist on the alternative? Because "better" is a comparison, and a comparison needs two things. Say your tool is faster, and the first question in the reader's head is: faster than what? If you don't answer, they'll answer it themselves, and they'll pick whatever they use now, which may be a fair choice or may not. You might as well pick the comparison for them, on purpose, and pick the true one.

Here's the surprise for most engineers. The alternative is rarely a competitor's product. Usually it's a spreadsheet, an inbox, a colleague who knows how, or nothing at all, meaning the person just lives with the problem. Your real competition for the lab manager's attention is the habit she already has, not another startup.

### Why the field built it this way

The word "positioning" comes out of advertising. Al Ries and Jack Trout popularized it in the 1970s and in their 1981 book *Positioning: The Battle for Your Mind*. Their central claim was that a position lives in the prospect's head, not in the product. You don't decide your position. The listener files you somewhere, and your job is to influence where.

Geoffrey Moore turned that idea into a sentence you can fill in. In *Crossing the Chasm* (1991) he gave a template that product teams still use:

In paraphrase: name the customer and need, identify your product category and benefit, then explain what makes it different from the alternative the customer already uses.

Look at the blanks: a *who*, a *need*, a *benefit*, and an *unlike*. Moore built the alternative into the grammar. You can't finish the sentence without naming it.

April Dunford pushed further in *Obviously Awesome* (2019). She treats the fill-in sentence as a summary and puts the work in its components: competitive alternatives, unique attributes, the value those attributes create, the customers who care most about that value, and the market category that makes the value easy to see. Her key move is the order. She starts with the competitive alternatives, meaning what the customer would do if your product didn't exist, and derives everything else from there. Uniqueness only means something relative to an alternative. Value only means something to a particular customer.

*[Figure 02: Three turns in positioning](figures/01-audience-positioning.md#f02). What became easier to test as the frameworks changed?*

So the field went from "a position lives in the mind" to "a position is a sentence" to "a position starts from the alternative." What was it optimizing for? Testability. A claim anchored to a named alternative can be checked, because you can put the two side by side and see which one wins for this person. What did it give up? Breadth. Once you name one person and one alternative, you've admitted you are not for everyone. Engineers often resist this because it feels like leaving value on the table. It isn't. A claim aimed at everyone is heard by no one in particular.

### Feature, outcome, evidence

You need three layers, and it helps to keep them separate.

The **feature** is what the system contains: a retrieval pipeline, a fine-tuned classifier, a Figma plugin with twelve commands. The **outcome** is what a particular person can now do differently: answer a question in a minute instead of an hour, or skip a step they hated. The **evidence** is what you can show that makes the outcome believable: a demo on real inputs, a measured comparison with the alternative, a log of what the system actually did.

Nina's two readers both need all three layers, but they enter at different doors. The technical reviewer comes in through the evidence ("show me the benchmark") and works up to the outcome. The adopter comes in through the outcome ("what changes for me?") and only then asks for evidence. If you open with the benchmark for the adopter, she has to translate a number into a consequence on her own, and most people won't. If you open with a sweeping outcome for the reviewer, he starts looking for the trick.

*[Figure 03: Two readers, three layers](figures/01-audience-positioning.md#f03). Where does each reader enter, and what do both need?*

### Worked example: the lab manager

This is a teaching example, not a real deployment.

**The problem.** A student team has built a tool that reads a lab's equipment-request inbox. Write the one-line description the team will use with the lab manager.

**What's given.** The system reads each incoming request email. It pulls out the instrument, the requested dates, and the requester, then checks whether the documents the lab requires, such as a training certificate, are attached. It shows every request in a list with a status. It doesn't touch the lab's booking calendar. Reservations still happen in the lab's own scheduling system.

**What's asked.** One line for the lab manager.

**The reasoning.**

*Person.* The lab manager who handles equipment requests. Not "lab staff," and not "the research community."

*Decision.* Whether to try the tool on next week's inbox instead of her usual routine. That is a small, reversible decision, and that's good. Small decisions are easier to say yes to.

*Alternative.* Email plus a shared spreadsheet. For each request she opens the email, reads it, checks the attachments, copies the fields into the spreadsheet, and decides whether the request is ready.

*Where the alternative hurts.* Look at the steps and find the one that costs the most for the least judgment. She has to open every email, including the ones that are incomplete at a glance. Deciding whether to approve an unusual request is her expertise, and she wouldn't want to hand it off. Opening forty emails to find the six that are ready is just labor.

*Feature line.* "We built a retrieval system." That names the implementation. She can't tell from it what changes in her week.

*Outcome line.* "Find which requests are ready to schedule without opening every email." This one names her friction, compares against her alternative ("without opening every email"), and describes something she can do differently.

**The check.** Now read the outcome line against the capabilities, word by word. "Find which requests": yes, the system lists and sorts them. "Are ready": only if "ready" means something the system can check, such as required fields present and required documents attached. If "ready" also includes "the instrument is free that week," the system can't know that, because it never sees the calendar. So the team has to define "ready" narrowly, and the demonstration has to show that definition. "To schedule": careful here. A quick reader might hear "schedules them." The line doesn't say the system books anything, and it must not imply it can confirm a reservation when all it does is find the underlying request. The demo should end at the hand-off: here are the six complete requests, and you take it from here in your scheduler.

**The general lesson.** You get the outcome line from the alternative's friction, then you check it against what the system can actually do. The first step makes the line worth hearing. The second makes it true.

### Where students go wrong

The most common mistake is writing for "everyone." It feels generous and comes out vague. The second is borrowing the outcome from the roadmap and describing what the system *will* do after the next three features ship. The reader can't tell the difference until the demo, and then the gap costs you more than a modest claim would have. The third is mixing up the two readers, so the adopter gets the architecture slide and the reviewer gets the promise. The fourth is treating "the alternative" as a list of rival products when the true alternative is the person's current routine. If you can't describe that routine step by step, you haven't found your audience yet. You've found a category.

## Five tests for positioning

### What positioning commits you to

Audience work gives you raw material: a person, a decision, an alternative, a friction point. Positioning is the commitment. It decides which audience gets the headline and what you promise them, relative to what they already do. A project can serve several audiences, but a headline can't. So positioning is a choice, and like any design choice it shows what you value.

How do you know if a position is any good? Nina’s lecture uses five tests. Each catches a different way a claim can fail.

| Test | What to find out |
| --- | --- |
| Elevator | Can someone repeat the point in one sentence? |
| Trust | Does the claim match what you can show? Do you acknowledge the limitations? |
| Empathy | Is the person's problem recognizable before you name your solution? |
| Story | Can the listener explain the problem, your insight, and what changes? |
| Scarcity | What makes this a better choice than the available alternatives for this audience, now? |

### The machinery of each test

**Elevator** catches the claim that doesn't travel. Notice the wording: the test is whether *someone* can repeat the point, not whether *you* can say it in one sentence. You're the tapper, and you can always say it, because you hear the melody. The real test is whether the listener can carry it to the next room. Your work is mostly discussed when you're not present: in a meeting you aren't invited to, in a forwarded message, in a manager's summary. A claim that can't be repeated never reaches those rooms.

**Trust** catches the claim that outruns its evidence. It has two halves, and both count. The first half, whether the claim matches what you can show, is a strict ceiling: you may promise exactly what you can demonstrate and nothing more. The second half, acknowledging limitations, surprises people. Saying what the system doesn't do makes the rest of what you say more believable, because it shows the reader you've drawn the boundary yourself and they don't have to hunt for it. In this course every agent you build carries a contract and a log of what it did. Those logs aren't only for debugging. They're the raw material of the trust test: when someone asks "how do you know it does that?", you can point at a run.

**Empathy** catches the claim that opens with the solution. It's a test of order. If the person's problem is recognizable before you name your solution, the solution lands as an answer. If you lead with the solution, it lands as a product looking for a reason to exist, and the reader has to work backward to find out whether it applies to them. Most won't.

**Story** catches the claim with no insight in the middle. A story here has three parts: the problem, your insight, and what changes. Engineers usually supply the first and third and skip the middle. The insight is the reason your approach works where the obvious approach didn't, and it's what makes the outcome believable rather than lucky. "Requests sit unread; now they're sorted" is a before and after. "Requests sit unread because most of the reading is checking for attachments, which a machine can do; now the manager reads only the complete ones" is a story, because the listener can explain *why*.

**Scarcity** catches the claim that's true but not special. A useful way to run this test is [Guy Kawasaki’s value–uniqueness matrix](https://guykawasaki.com/what-i-learned-from-steve-jobs/). One axis is how unique your offering is; the other is how valuable it is to the customer. If it’s valuable but common, buyers may compare largely on price. If it's unique but not valuable, nobody needs it, and Kawasaki has given that corner some unflattering names over the years. If it's neither, there's nothing worth fighting for. The goal is the corner where the offering is both unique and valuable.

*[Figure 04: Value × uniqueness](figures/01-audience-positioning.md#f04). How does the same tool look against a different alternative?*

Two words in the scarcity row deserve attention. *For this audience*: uniqueness is relative to an alternative, and value is relative to a person, so a single project can sit in the target corner for one audience and the price corner for another. *Now*: alternatives move. A feature that was scarce last year may be a checkbox in a general-purpose tool this year. A scarcity claim has a shelf life, and you should know roughly when yours expires.

### The tests pull against each other

Here's the interesting trade-off. The five tests aren't independent, and some of them conflict.

Elevator wants the claim short. Trust wants qualifiers. Empathy wants the problem stated first, which adds words. A claim that tries to satisfy all three in one sentence turns into a hedged paragraph that nobody can repeat. So you split the job across sentences: a headline short enough to repeat, the limitation in the sentence right after it, and the problem either in the headline or just before it. The headline carries the elevator test. The sentences around it carry trust and empathy. No single sentence has to pass all five tests. The whole introduction does.

### Worked example: running the tests

Back to the lab tool. This is still a teaching example. Here are three candidate headlines.

**A.** "An LLM-powered retrieval pipeline for lab operations."
**B.** "Schedule any instrument in one click."
**C.** "See which equipment requests are complete and ready for you to schedule, without opening every email."

Run each one through the tests.

| | Elevator | Trust | Empathy | Story | Scarcity |
| --- | --- | --- | --- | --- | --- |
| A | Repeatable, but what gets repeated is jargon | Can't fail what it doesn't claim | Fails: no problem named | Fails: no problem, no change | Fails: names a mechanism, not an advantage |
| B | Passes easily | **Fails**: the system doesn't book anything | Weak: assumes scheduling is the pain | Fails: no insight | Can't be judged, because the claim is false |
| C | Passes, though longer | Passes if the demo stops at the hand-off | Passes: the pain is "opening every email" | Passes with one more sentence of insight | Depends on the alternative (see below) |

*[Figure 05: Five tests, three headlines](figures/01-audience-positioning.md#f05). Which problem should the writer fix first?*

Headline A is what engineers write by default. It's the tapper's sentence. Headline B is what you write after someone tells you to "focus on benefits" without telling you to check them. It's the most dangerous of the three, because it passes the elevator test so well. People will repeat it, and every repetition spreads a claim the system can't keep. Headline C is the one to build on. Notice the small revision from the earlier version: "complete and ready for *you* to schedule." The words "for you" put the scheduling back in the manager's hands, so the line can't be heard as a booking feature.

C still needs two supporting sentences, one for trust and one for story:

> It reads each request, checks that the required documents are attached, and sorts complete requests to the top. Booking still happens in your scheduler; the tool never touches the calendar.

The scarcity test is where you have to be honest. Against the shared spreadsheet, the tool is unique and valuable, because the spreadsheet does no reading at all. Against a general-purpose AI assistant that can summarize an inbox, the distinction is thinner. What the tool has that the general assistant lacks is the lab's own definition of a complete request: which documents each instrument requires, and which fields must be filled in. That's real, but it's narrow, and it's exactly the kind of advantage that erodes as general tools get better at taking instructions. Write the scarcity claim around that definition, and know that it has a shelf life.

Now a second audience. The same tool could serve a graduate student who submits requests and keeps getting them bounced for missing paperwork. For her, the outcome is different: "Know what's missing from your request before the lab manager has to ask." Both positions are legitimate. They describe different outcomes of the same system, and you can't headline both. Choose which audience gets the headline. Then make the supporting example demonstrate the promised outcome. If the headline is the manager's, the demo is a sorted inbox. If it's the student's, the demo is a request bounced back with "training certificate missing" before it reaches anyone. A manager's headline over a student's demo fails the trust test even though every individual claim is true, because the reader was promised one thing and shown another.

Finally, run the elevator test the honest way: on another person. Give a classmate your headline and supporting sentences, talk about something else for ten minutes, then ask them what the tool does. Suppose they say, "It books the microscope for you." That isn't their mistake. It tells you the wording invites an overclaim. If a peer remembers an outcome you cannot support, revise the wording.

### Where students go wrong

The first mistake is treating scarcity as urgency marketing: "limited spots," countdown timers, invented exclusivity. Robert Cialdini's work on influence describes how perceived scarcity can push people toward a choice, and that's exactly why manufactured scarcity is a trap here. It fails the trust test the moment anyone looks closely. The scarcity this chapter asks about is real: what you offer this person, now, that their alternative doesn't. The second mistake is stopping after the elevator test, because a repeatable sentence feels finished. Headline B shows how a repeatable sentence can be the worst one on the table. The third mistake is thinking limitations weaken a pitch. Leaving them out only delays the moment the reader finds them, and that moment costs you more than saying them up front would have.

## Personal brand follows the work

### The same machinery, pointed at you

Everything so far applies with one substitution. Put yourself where the product was.

The person is now someone deciding whether to hire you, recommend you, or collaborate with you. The decision is that choice. The alternative is the other people they could call, or doing the work themselves, or doing nothing. The outcome is what changes for them if they pick you. The five tests apply unchanged. Can someone repeat what you do in a sentence? Does the claim match what you can show? Is their problem visible before your résumé is? Is there an insight in your story? What do you offer this person that the alternatives don't?

That's why personal brand comes third in this chapter and not first. It's not a separate subject. It's positioning with you as the subject.

### Why the field ended up here

One influential early statement is Tom Peters's article "The Brand Called You" ran in *Fast Company* in August 1997. He argued that each of us needs to be head marketer for the brand called You. In the quarter-century since, "personal brand" has slid toward something Peters's own defenders say he never meant: a logo, a color palette, an adjective list, a posting schedule. They argue his point was about the value you deliver through your work.

Nina’s Kawasaki lecture takes a practical line: keep visible evidence of where you worked and what you accomplished. Give other people something to learn from or recommend. In its examples, the reputation follows the contribution rather than being manufactured by a posting schedule.

Put those together and you get the design philosophy this chapter adopts: **the brand follows the work.** The work is what you did. The brand is the record someone else can inspect and repeat. The record has to come first.

### Why adjectives fail

Here's a bio you have seen a hundred times:

> Passionate, detail-oriented engineer with strong communication skills and a love of solving hard problems.

Run it through the tests. Elevator: it's repeatable, but what gets repeated carries no information, because every bio says the same thing. Trust: there's nothing to inspect, so it can't fail, and it can't earn trust either. Empathy: no reader's problem appears anywhere. Story: no problem, no insight, no change. Scarcity: zero, since thousands of people use these exact words. An adjective list fails every test except the one it passes uselessly.

The fix isn't better adjectives. Introduce personal branding with evidence, not an adjective list. Keep a record of one thing you built, who benefited, and where someone can inspect it. Describe the work plainly enough for another person to recommend it.

That last sentence is the elevator test run on a third party, and it's the strictest version of the test. A recommendation is a repeat. When someone says "you should talk to her, she built the thing that sorts the lab's equipment requests," your positioning has done its job in a room you weren't in.

### Worked example: one entry in an evidence record

This is a teaching example. The bracketed fields are what a student would fill in from their own project, not data.

**The problem.** A student on the lab-tool team wants to turn the project into the first entry of an evidence record.

**What's given.** The project from the earlier examples. A team of three. The student wrote the attachment checker and the evaluation set.

**The reasoning, field by field.**

*What I built.* "An attachment checker for a lab's equipment-request inbox: it reads each request and flags which required documents are missing." The student describes their own part, not the whole team's. Claiming the whole project would fail the trust test the moment a teammate is asked.

*Who benefited, and how I know.* "The lab manager, who no longer opens incomplete requests. On [n] archived requests, the checker's complete/incomplete call matched the manager's own call on [k]." The second sentence is the evidence. If the student never ran that comparison, the honest version is "tested on [n] archived requests; not yet compared against the manager's calls." A weaker claim that's true beats a stronger one that isn't.

*Where someone can inspect it.* A repository link, a two-minute demo video that ends at the hand-off to the scheduler, and one logged run showing inputs and outputs.

*What it doesn't do.* "It doesn't book instruments. Scanned attachments it can't read are flagged for manual review rather than guessed at." (In a real entry, this line reports the limitations the student actually observed.)

*The recommendable sentence.* "I built the part of a lab-request tool that checks whether each request has its required documents, so the lab manager only opens complete ones."

**The check.** Hand only the entry to a classmate and ask them to write one sentence recommending you. If their sentence matches your recommendable sentence in substance, the entry works. If they write "she's a strong engineer," the entry didn't give them anything specific to repeat. Go back and find out which field is vague.

**The general lesson.** Each field of the record answers one of the five tests ahead of time. *What I built* and the recommendable sentence handle elevator. *How I know*, *where to inspect*, and *what it doesn't do* handle trust. *Who benefited* handles empathy and scarcity. Story comes from linking them: the manager's problem, the insight that checking attachments is machine work, and the change.

*[Figure 06: Evidence record, not adjective list](figures/01-audience-positioning.md#f06). Can the reader find the contributor’s actual work and its limits?*

The reader of your record changes with your direction. A design lead looking at a portfolio, an engineering manager looking at a repository, and a researcher looking for a collaborator are three different people with three different alternatives. They're making the same kind of decision, though, and the same record serves all three if you choose which entry gets the headline for each one. Week 12 comes back to this record and turns it into a portfolio story.

### Where students go wrong

The first mistake is treating brand as aesthetics: a logo, a palette, a nice portfolio template with nothing inspectable inside it. Those things matter later, and they come after the record. The second is treating brand as volume: posting often about work you haven't done. That builds reach for a claim that will fail the trust test. The third is claiming team work as solo work. It's the personal version of Headline B: easy to repeat, and every repetition spreads a claim you can't support.

## Putting it together

Look at the order of the chapter. Audience first, because you can't position anything until you know who's choosing and what they choose between. Positioning second, because the audience work gives you raw material, but only a commitment produces a headline. Personal brand third, because once you have the machinery, pointing it at yourself takes one substitution.

Here's a full worked example that uses all three. It's the project page the lab-tool team might publish, still as a teaching example:

> **See which equipment requests are complete and ready for you to schedule, without opening every email.**
>
> If you manage a shared instrument, you know the routine: open each request, check for the training certificate, copy the dates into the spreadsheet, and only then find out it was incomplete. Most of that reading is checking for attachments, which a machine can do. This tool reads each request, checks the required documents for that instrument, and sorts complete requests to the top. Booking still happens in your scheduler; the tool never touches the calendar.
>
> [Two-minute demo: a real-looking inbox of anonymized requests, sorted; ends at the hand-off.]
>
> Built by [team]. [Student] wrote the attachment checker and the evaluation set: [link to repo] · [link to logged run].

Now map each element to the tests. The bold headline is the elevator test: one sentence, written so a peer can't hear it as "books the microscope." The first sentence of the paragraph is the empathy test: the manager's routine appears before the tool does. "Most of that reading is checking for attachments, which a machine can do" is the insight that makes it a story. "Booking still happens in your scheduler" is the limitation half of the trust test, and the demo plus the logged run are the evidence half. Scarcity sits in "the required documents for that instrument," the lab-specific knowledge a general-purpose summarizer doesn't have. The last line is where the project feeds each team member's evidence record.

*[Figure 07: Every sentence has a job](figures/01-audience-positioning.md#f07). Can a reader connect each claim to evidence or a boundary?*

Here's the one idea to take with you. **Every claim is a comparison, made to a particular person, that you have to be able to show.** A feature isn't a comparison. An adjective isn't something you can show. "For everyone" isn't a particular person. Each failure in this chapter breaks at least one of those three conditions.

There's also a mistake to watch for when you apply all this: drifting from the true claim to the catchy claim. It happens one revision at a time, each edit making the sentence a little more repeatable and a little less supportable, until you've written Headline B without noticing. The peer-retelling check is how you catch the drift.

If you can explain to someone else why "schedule any instrument in one click" is worse than the longer, plainer headline, even though it's shorter and more exciting, you've understood the chapter. Next week takes up brand architecture: how several offerings, or several of your own projects, relate under one name. That's where the evidence record starts to have more than one entry.

## What would change my mind

I'm confident about the audience and positioning machinery. It has a long lineage, from Ries and Trout to Moore to Dunford, and it holds up when you test it on real projects. I'm less sure about two other claims in this chapter, and I want to tell you where they could break.

**"The brand follows the work."** `[contested]` This holds up well when the reader is someone who will inspect your record: a hiring manager who clicks the repo, a collaborator who watches the demo. It's weaker where attention comes before inspection. Some opportunities go to people with reach, and the evidence gets examined later or never. I don't have a study showing that evidence-first branding wins in every channel, and I'd change my emphasis if I saw good data showing that visibility gained before the work reliably leads to better work opportunities than the record does. My working answer is that reach without a record is a loan against a claim, and loans come due. That's an argument, not a measurement.

**The shelf life of scarcity.** `[HYPOTHESIS]` I've argued that scarcity claims expire as alternatives improve. If general-purpose AI tools keep getting better at following a team's specific rules, the lab tool's advantage (knowing what "complete" means for this lab) could shrink to nothing. Then what's scarce isn't the build but the judgment that went into defining "complete" with the manager. I think that's where scarcity is moving for engineers in general, but it's a forecast, and forecasts are what you should trust least in a chapter like this.

## From lecture to lab

The [Week 1 AI lab](../../../labs/01-creative-engineer.md) takes these design ideas into the saved Jung AI result. Pick the brand editor’s immediate decision, turn the technical result into a useful next action, and check whether a peer reads the promise as intended. All eleven exercises are in the lab. The lecture’s lab-request example stays here as a worked design case.

## Sources

- Nina Harris, *Engineering to Business: Translating Technical Brilliance into Compelling Stories* and *Guy Kawasaki’s Personal Branding Philosophy*. Course lecture decks.
- Elizabeth L. Newton (1990), [*The Rocky Road from Actions to Intentions*](https://gwern.net/doc/psychology/cognitive-bias/illusion-of-depth/1990-newton.pdf#page=49), Stanford dissertation, Study I, Part I, Table 1. Chip and Dan Heath later discuss the case in *Made to Stick* (Random House, 2007).
- Al Ries and Jack Trout (1981), *Positioning: The Battle for Your Mind*. McGraw-Hill.
- Geoffrey A. Moore (1991), *Crossing the Chasm*. The positioning template is paraphrased.
- April Dunford (2019), *Obviously Awesome*; see her [quickstart guide to positioning](https://www.aprildunford.com/post/a-quickstart-guide-to-positioning).
- Guy Kawasaki (2004), *The Art of the Start*. See Kawasaki’s own [explanation of value and uniqueness](https://guykawasaki.com/what-i-learned-from-steve-jobs/).
- Tom Peters (1997), [“The Brand Called You”](https://www.fastcompany.com/28905/brand-called-you), *Fast Company*.
- Robert B. Cialdini (1984), *Influence: The Psychology of Persuasion*. William Morrow.
