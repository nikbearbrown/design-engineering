# Week 08 · The Same 10 Images: Midterm Design Critique

[Design lecture chapters](README.md) · [Previous](07-accessibility-personal-brand.md) · [Next](09-brand-trust-and-credible-claims.md)

**Lecture source:** Nina Harris, *The Same 10 Images; The Creative Unconscious*. Chapter adaptation; worked examples are teaching examples unless noted.

## Familiar is not the same as recognizable

On January 3, 2011, Edith Zimmerman, then editor of the website The Hairpin, published a post titled "Women Laughing Alone With Salad." It consisted of eighteen stock photographs and no text. Each one showed a woman by herself, delighted by a bowl of salad. The post went viral almost immediately, and the reason is worth noticing: readers had already seen these images, many times, without ever registering that they had. The repetition was invisible until someone put the copies side by side.

Fourteen years later, in December 2025, a team led by Arend Hintze published a study in the journal *Patterns*. They connected an image generator to an image-describing model and let the two pass a scene back and forth — image, caption, image, caption — with no human involved. They started from a hundred deliberately varied prompts and ran 700 of these loops across a range of randomness settings, a hundred rounds each. The runs converged on nearly identical visuals, grouped into just twelve dominant motifs: stormy lighthouses, gothic cathedrals, pastoral landscapes, formal interiors. The authors called the result "visual elevator music."

One story is about people choosing stock photos. The other is about machines generating images. They have the same shape. In both, nobody set out to make the same picture, and the same pictures came out anyway.

Here's the puzzle this chapter works on. If nobody intends sameness, where does it come from? And how would you know whether your own midterm work has it?

Nina's deck begins with stock photography, before generators entered the picture. People searching under similar briefs and similar time pressure find similar images, pick defaults that seem adequate, and repeat the same visual idea. Templates do the same thing. A generator makes the repetition quicker. But the deck locates the real problem somewhere else, and it's the sentence this chapter is built on: **the design problem is that nobody has decided what this artifact should say that a generic one cannot.**

That's a decision, not a tool setting. You can't download it or prompt your way to it. And it's the decision every week of this course so far has been preparing you to make.

### What you'll be able to do

By the end of this chapter, you can:

- **Explain** why stock libraries, templates and generators converge on the same images, and **calculate** how concentrated a set of choices is using a simple probability model.
- **Run** the covered-logo test on two pieces of work and **diagnose** which decisions — subject, cropping, hierarchy, voice, point of view, palette — carry their distinctiveness.
- **Distinguish** a familiar control, which should stay conventional, from a distinctive message, which shouldn't.
- **Set up** a fair comparison of two design directions — same display size, same information, same audience — and **compute** matched viewing conditions from visual angle.
- **Facilitate** a critique that collects interpretations rather than preferences, and **revise** a design to fix an observed misunderstanding.
- **Retest** a revision against an accessibility check from Week 07 and **report** the first result and the retest.

### What you need coming in

Everything so far. This is the midterm critique, and it draws on each earlier week: positioning from Week 01 (what you stand for), architecture from Week 02 (what's connected to what), archetypes from Week 03 and voice from Week 04 (what character and words carry the message), hierarchy from Week 05 and color and type from Week 06 (how it's arranged and set), and accessibility from Week 07 (who can actually read and act on it). Bring your midterm piece and at least one alternative direction for it.

Week 09 turns to brand trust and credible claims. This week asks whether your work is recognizably yours. Next week asks whether what it claims is true.

## Where sameness comes from

### Reasonable choices, shared defaults

Start with how a single choice gets made. You have a brief — "sign-up graphic for a demo," say — a deadline, and a library. You type the obvious search terms, because they're obvious. The library returns results in ranked order. You look at the first screen or two, find something adequate, and move on. Every step is reasonable. Nobody would call it lazy.

Now multiply. Hundreds of people with similar briefs type similar terms, get the same ranked results, and look at the same first screens. Each one makes a reasonable choice. Collectively, they pick from a very small pool. If the ranking itself favors images that others have chosen before, the concentration feeds on itself.

Templates work the same way one level up. A template is a set of decisions — layout, type pairing, image placement — made once by someone else, for everyone. Using one isn't wrong; it's often the right call for a routine document. But every unchanged default is a decision you didn't make, shared with everyone else who didn't make it either.

Generators move the same mechanism inside the tool. An image model learns which visual patterns are common and produces probable images. When a prompt leaves something unspecified — the angle, the light, who's in the frame, what they're doing — the model fills the gap with a probable choice. Probable, across a whole population of users, means similar. The evidence points the same way in writing: in a 2024 experiment published in *Science Advances*, Anil Doshi and Oliver Hauser found that short stories written with ideas from a language model were rated as more creative individually, but were more similar to one another than stories written without them. Better for each writer; narrower for everyone. The Hintze study shows the extreme case: remove the human from the loop entirely and the outputs collapse toward a dozen motifs.

Why are these tools built this way? Because their job is to deliver adequate results fast for the typical request, and they're good at it. A stock library that surfaced its least-chosen images first would frustrate most of its customers. A generator that ignored probability would produce noise. The tools optimize for the median brief. The cost of that optimization — sameness — lands on whoever needed something other than the median.

### A model you can calculate

You can see the mechanism in numbers with a deliberately simple model. It's an illustration, not data about any real library.

Suppose a search returns $N = 1000$ images in ranked order, and the chance that a designer picks the image at rank $i$ falls off with rank:

$$p_i = \frac{1/i^{\,s}}{\sum_{k=1}^{N} 1/k^{\,s}}$$

This is a Zipf distribution. The exponent $s$ controls how steeply attention drops: $s = 1$ means the second result is picked half as often as the first, the third a third as often, and so on. Larger $s$ means people stop scrolling sooner.

How concentrated are the choices? One measure comes from ecology. Edward Simpson proposed it in 1949 to measure the diversity of species: the probability that two individuals drawn at random belong to the same species. Here, that's the probability that two designers working independently pick the same image:

$$D = \sum_{i=1}^{N} p_i^{\,2}$$

### Worked example: how many of 30 designers end up with the same image?

**The problem.** Thirty designers at different organizations independently search the same library with the same terms. Under the model, how concentrated are their picks? Compare that with what would happen if every image were equally likely.

**What's given (model assumptions).** $N = 1000$ results; $n = 30$ designers; attention exponent $s = 1$, then $s = 1.2$ as a sensitivity check.

**Step 1 — Share of picks landing in the top ten.** With $s = 1$, the top ten results take $\sum_{i=1}^{10} p_i = 0.391$ of all picks. With $s = 1.2$, that rises to $0.569$. So under these assumptions, roughly 40 to 57 percent of all choices come from the same ten images out of a thousand. This illustrates the deck’s title; it does not measure any real stock library.

**Step 2 — The chance two designers collide.** With $s = 1$, $D = 0.0293$. If all thousand images were equally likely, $D$ would be $1/1000 = 0.001$. Concentration makes a collision about 29 times more likely.

**Step 3 — Count the collisions in a room of thirty.** Thirty designers form $\binom{30}{2} = 435$ pairs. The expected number of pairs who picked the same image is $435 \times D$:

- Zipf, $s = 1$: $435 \times D \approx 12.8$ pairs.
- Uniform: $435 \times 0.001 \approx 0.4$ pairs.

**Step 4 — Count the distinct images.** The expected number of different images among the thirty picks is $\sum_i \left(1 - (1 - p_i)^{30}\right)$. With $s = 1$, that's about 23.4; with $s = 1.2$, about 18.8; with uniform choice, about 29.6. In the steeper case, eleven of the thirty designers have, in effect, made a choice someone else in the room already made.

**Sanity check.** Does the direction make sense? If everyone looked at every result equally, collisions would be rare: thirty picks from a thousand barely overlap. The model only produces sameness because attention concentrates at the top, and the steeper the drop-off (larger $s$), the worse it gets. That matches the mechanism described above. Notice too that nobody in the model is careless; each designer makes an independent, reasonable choice. ✓

**The general lesson.** Sameness is the expected result of reasonable individual choices under shared defaults. Which points to the fix. Scrolling to result #47 doesn't help — that's random distinctiveness, and it says nothing. What changes the outcome is changing the query itself, and the query changes only when you've decided what this artifact needs to say that the generic one can't.

![Cumulative shares for ranked and uniform choice](figures/week-08-choice-concentration.svg)

*Figure 1. In the ranked model, the first ten of 1,000 results account for 39.1% of choices, compared with 1.0% under uniform choice.*

### Where this goes wrong

People blame the tool. Stock libraries, templates and generators are doing their jobs. The missing ingredient is a decision upstream of the tool, and switching tools without making it just moves the sameness somewhere else.

People try to fix sameness by picking something odd. An unusual image chosen to be unusual is distinctive in the way a typo is distinctive. It's different without saying anything, and the audience can't tell what it's supposed to mean.

And people treat style as a cure. Adding "in a bold editorial style" to a prompt changes the surface while keeping the probable content: the same people looking at the same laptop, now in a different filter. The deck's question isn't about style. It's about what the artifact says.

## The covered-logo test

### What makes something recognizable

Nina's deck gives you a quick test. Put two pieces side by side and cover their logos. Ask what tells you they came from different organizations.

The marketing researcher Jenni Romaniuk, at the Ehrenberg-Bass Institute, built a vocabulary for what this test measures. She calls the non-name elements that make people think of a brand — colors, shapes, characters, type, sounds — **distinctive assets**, and she judges them on two criteria. **Fame**: what share of people link the element to the brand at all. **Uniqueness**: whether it points to *only* that brand rather than to competitors too. An element can be famous and still not unique; a lot of people associate a particular blue with banks, but it doesn't tell them *which* bank.

The covered-logo test is a fast, informal uniqueness check. Remove the name, and see whether anything left still points back to its source.

Nina's deck names the places to look. When the only answer is the color palette, inspect the other decisions:

- **Subject** — what the image shows.
- **Cropping** — how much of it, and from how close.
- **Hierarchy** — what the eye meets first, second and third (Week 05).
- **Voice** — how the words sound (Week 04).
- **Point of view** — whose eyes the composition looks through: a spectator watching people at a laptop, or the person at the keyboard, or the thing on the screen.

Palette counts too, but it's the weakest place for distinctiveness to live alone. Colors are easy to share and hard to own, and as Week 05 showed, a palette that differs mainly in hue can nearly vanish in grayscale.

### When even the logos converge

Here's a real case where the covered-logo test fails at the logo itself. Starting in 2012, when Hedi Slimane dropped "Yves" from Yves Saint Laurent's name and set the new wordmark in Helvetica, a run of luxury fashion houses replaced distinctive logotypes with similar all-caps sans-serifs. By 2018 the list included Celine (which dropped the accent from its name), Burberry (which removed its equestrian knight and ornate lettering), Balenciaga, Balmain and Berluti. Designers and journalists called the result "blanding." The reasons the brands and their designers gave were practical — clean sans-serifs read well on screens and work across many formats — and the practical case was real. But once the wordmarks were set in nearly the same style, the logos stopped doing distinctive work, and every other element had to carry it. Since then, several houses have moved back toward heritage marks. In February 2023, under its new chief creative officer Daniel Lee, Burberry replaced its 2018 sans-serif wordmark with a serif one and brought back its Equestrian Knight, a design that won a public logo competition around 1901 — and the design press greeted it as a break from the sameness.

The lesson isn't that sans-serifs are bad. It's that each house solved a sensible problem — legibility on phones — by moving toward the same solution as everyone else, and lost uniqueness as a side effect. That's the stock-photo mechanism again, applied to logos.

### Familiar controls, distinctive messages

The deck adds a caution you should take seriously: familiar patterns are often useful for navigation. Jakob Nielsen formulated what he calls Jakob's Law in 2000: users spend most of their time on other sites, so they expect yours to work the way those sites do. When a design departs from those expectations, people have to stop and figure it out, and usability suffers.

So the goal isn't to make everything distinctive. It's to put distinctiveness in the right place. A useful rule: **be conventional where people act, and distinctive where they decide whether to care.** The Register button should look like a button. The menu should be where menus go. The image, the headline, the point of view and the voice — the parts that answer "why should I come to this?" — are where distinctiveness belongs. The deck's warning is about confusing the two: a familiar control is good design; a familiar message is a missed opportunity.

### Worked example: a covered-logo audit

**The problem.** Two student labs have each made a poster for a demo day. Run the covered-logo test and identify where each one's distinctiveness lives — if anywhere.

**What's given (teaching example).** Both posters, logos covered:

- *Poster 1:* photo of three people looking at a laptop, shot from behind and to the side; headline "Join Us for an Exciting Demo Day!"; details block below; blue palette.
- *Poster 2:* photo of four people looking at a monitor, shot from behind and to the side; headline "Come See What We've Been Building!"; details block below; green palette.

**Step 1 — Fill in the audit grid.**

| Decision | Poster 1 | Poster 2 | Different? |
| --- | --- | --- | --- |
| Subject | People looking at a screen | People looking at a screen | No |
| Cropping | Medium-wide, screen not visible | Medium-wide, screen not visible | No |
| Hierarchy | Photo → headline → details | Photo → headline → details | No |
| Voice | Generic enthusiasm | Generic enthusiasm | No |
| Point of view | Spectator behind the audience | Spectator behind the audience | No |
| Palette | Blue | Green | Yes |

**Step 2 — Read the grid.** Only the palette differs. In Week 02's terms, palette is the only edge connecting each poster to its lab, and it's a thin one. Neither poster tells you what either lab built. In fact, neither shows the screen at all: the one thing that would differ between the two demos is cropped out of both.

**Step 3 — Find the decision that's missing.** Ask each lab the deck's question: what should this poster say that a generic demo poster can't? Suppose Lab 1 built a tool that turns a hand-drawn sketch into a working web page, and Lab 2 built a sensor that tells your phone when a plant needs water. (Both projects are invented for the example.) Now the subject, the crop and the point of view all have somewhere to go: Lab 1's image is a sketch on paper next to the page it became; Lab 2's is the sensor in the soil with the phone notification beside it. Voice follows: "Draw a page. Watch it load." "Your plant will text you."

**Sanity check.** Cover the logos on the revised versions. Could you tell them apart in grayscale, with the palettes swapped? Yes — the subject alone does it. The distinctiveness has moved from the weakest decision to the strongest. ✓

**The general lesson.** When the covered-logo test fails, the fix is rarely in the failing element. Don't change the blue. Go back to what the work is *for* and let that decision change the subject, the crop, the point of view and the words.

### Where this goes wrong

People chase novelty in the controls. A uniquely shaped Register button is distinctive and worse. Distinctiveness belongs in the message, not in the mechanics of acting on it.

People confuse their taste with distinctiveness. "I like this one" isn't a uniqueness test. The covered-logo test asks what *points to the source*, not what pleases the critic.

And people test with insiders. Your teammates know which poster is yours before the logo is covered. Ehrenberg-Bass guidance on distinctive assets stresses testing them unprompted with the people who'd actually encounter them, rather than relying on the makers' opinions, which tend to be biased. For a class critique, that means a peer who hasn't seen your project.

## The matched comparison

### Fair conditions before opinions

The deck's worked critique sets up the central exercise. A student lab needs a sign-up graphic for a prototype demo. One direction uses a generic photo of people looking at a laptop. The other uses a close view of the prototype and a short invitation to try the one action it demonstrates. Both can be made quickly. The second route may communicate what makes the event worth attending — but only if the crop shows something legible and the type still works from a distance.

Before anyone looks, make the comparison fair. Nina's deck sets three conditions: the same display size, the same information, the same audience. Same information means both directions carry identical event details, so neither wins by saying more. Same audience means the people judging are the people it's for, not your lab mates. Same display size is subtler than it sounds, because the graphic won't be seen at one size. It will be a poster on a hallway board and a thumbnail in a feed.

### Display size is really viewing angle

What determines whether a person can read text isn't its physical size. It's how large the text appears at the eye — its **visual angle**. Gordon Legge and Charles Bigelow's review of reading research gives the conversion for small angles:

$$\theta \approx 57.3 \times \frac{h}{d}$$

where $\theta$ is the angle in degrees, $h$ the physical height and $d$ the viewing distance, in the same units. Vision science measures print by its lowercase **x-height**. For normal vision, reading speed stays at its maximum down to a **critical print size** of about 0.2° of x-height; below that, reading slows. Legge and Bigelow describe a fluent range from roughly 0.2° to 2°. People with low vision need considerably larger angles, which is why 0.2° is a benchmark for this example, not an accessibility threshold or a design target.

### Worked example: making "same display size" mean something

**The problem.** The graphic will be printed as an A3 poster (297 mm wide) and read from about 2 meters in a hallway. It will also appear as a feed thumbnail about 60 mm wide on a phone held about 35 cm away. What x-height does the event-details line need, and how should you set up the comparison so both directions are judged under the conditions they'll actually meet?

**Step 1 — Minimum x-height on the poster.** Solve for $h$ at $\theta = 0.2°$ and $d = 2000$ mm:

$$h = \frac{0.2 \times 2000}{57.3} \approx 7.0 \text{ mm}$$

**Step 2 — What happens in the thumbnail.** The thumbnail shrinks everything by $60 / 297 \approx 0.202$. Suppose the poster's details line has a 10 mm x-height:

- Poster at 2 m: $57.3 \times 10 / 2000 \approx 0.29°$ — above the floor.
- Thumbnail: $10 \times 0.202 = 2.02$ mm, seen at 350 mm: $57.3 \times 2.02 / 350 \approx 0.33°$ — also above the floor.

Now try a 5 mm x-height: 0.14° on the poster and 0.17° in the thumbnail. Both are below the floor. Working backward, the thumbnail needs a poster x-height of about 6.0 mm to reach 0.2°, and the poster itself needs 7.0 mm, so the poster distance is the binding constraint here.

**Step 3 — Set up the comparison.** Show both directions at the angle they'll actually be seen. Pin both posters at eye height and have critics stand 2 meters back. For the thumbnail, show both on the same phone, at the same size, held at a normal distance. Don't compare them as full-screen images on a laptop at arm's length — that's the one condition neither will ever meet.

**Sanity check.** It seems strange that a tiny thumbnail and a large poster could subtend similar angles. Check it with your hand: a phone at 35 cm and a poster at 2 m can fill about the same part of your field of view. The numbers say the same thing — 0.29° and 0.33°. ✓

**The general lesson.** "Same display size" means the same viewing angle under realistic conditions. That's also how you test the deck's warning about the close crop: at the angle it will actually be seen, can a viewer say what the object is? If the prototype becomes an unreadable gray shape at 2 meters, the stronger idea has failed at the first step.

![A phone thumbnail and a hallway poster have nearly equal viewing angles at their expected distances](figures/week-08-viewing-angle.svg)

*Figure 2. A 2.02 mm x-height on a phone at 35 cm gives about 0.33°; a 10 mm x-height on an A3 poster at 2 m gives about 0.29°.*

### Asking questions that collect interpretations

The deck is specific about what to ask a peer: what event do they expect, what would they do next, and what made this one recognizable? And it's specific about what not to ask: which image they like.

The reason is the same one you met in Week 05's hierarchy test. A preference tells you how someone feels; it doesn't tell you what they understood. "I like the photo one" could mean it's clearer, prettier or more familiar. "I thought it was an electronics sale" tells you exactly what to fix.

A widely used structure for this kind of critique is the **Critical Response Process**, developed by the choreographer Liz Lerman in 1990 and since adopted well beyond dance. It has three roles — the maker, the responders and a facilitator — and four steps:

1. **Statements of meaning.** Responders say what was meaningful, striking or memorable in the work. No verdicts yet.
2. **Maker as questioner.** The maker asks the questions they need answered. The deck's three questions belong here.
3. **Neutral questions.** Responders ask the maker questions with no opinion built in — "What's the device in the photo?" rather than "Why is the photo so dark?"
4. **Permissioned opinions.** A responder who has an opinion asks first — "I have an opinion about the crop; do you want it?" — and the maker can say no.

Why this order? Each step delays judgment until the responders understand the work and the maker has asked for what they need. Step 3 is the useful discipline: turning "I don't like the crop" into "What did you want people to see in the crop?" usually reveals whether the problem is the crop or the critic's assumption.

### Worked example: a critique record and a revision

**The problem.** Run the deck's three questions on both directions of the lab sign-up graphic, record the interpretations, and revise to fix the observed misunderstanding.

**What's given (teaching example).** The prototype is the plant sensor from the audit example. Direction A: a stock-style photo of people around a laptop, headline "Prototype Demo Day." Direction B: a tight crop of the sensor's circuit board, headline "Try it." Same details block on both, shown at matched viewing conditions to four peers who haven't seen the project. (These responses illustrate the method; they aren't results from a real session.)

| Question | Direction A, typical answer | Direction B, typical answer |
| --- | --- | --- |
| What event do you expect? | "Some kind of tech demo" | "An electronics workshop? Maybe a hardware sale" |
| What would you do next? | "Sign up, I guess, if I'm free" | "Not sure what 'try it' means" |
| What made this one recognizable? | "Nothing really — looks like every event poster" | "The circuit board, but I don't know what it does" |

**Step 1 — Diagnose.** Direction A is understood but generic: people know it's a demo and nothing more. Direction B is distinctive but misread: the crop is so tight that the board has no context, and "Try it" has no object. The deck predicted this exact risk: the close view works only if the crop shows something legible.

**Step 2 — Revise the misunderstanding, not the taste.** Nobody said Direction B was ugly. They said they didn't know what the thing does. So widen the crop to show the sensor in a pot of soil with the phone notification beside it, and replace "Try it" with an invitation that names the one action: "Push it into the soil. Your phone will tell you when the plant is thirsty."

**Step 3 — Retest with new peers.** Someone who saw the first version knows what the device does, so their reading of the revision tells you nothing. Suppose new responders now answer "a demo of a plant sensor," "sign up to try it" and "the phone message next to the plant." All three questions now have the answers the lab intended.

**Sanity check.** Did the revision keep what made Direction B distinctive? Run the covered-logo test on it: subject, crop, point of view and voice all still point to this specific project. Did it fix what was broken? The next-action answers moved from "not sure" to "sign up to try it." ✓

**The general lesson.** A critique produces a misunderstanding to fix, not a winner to declare. The revision should answer the observed misreading as directly as possible, and the retest should use eyes that haven't already learned the answer.

## Putting it together: running the midterm critique

Here is the whole critique as one protocol. Each step uses a tool from this chapter or an earlier week.

1. **State the decision.** In one sentence, write what your piece says that a generic version couldn't. If you can't write it, stop here; no critique will fix a missing decision.
2. **Prepare matched boards.** Your direction and at least one alternative, carrying identical information, prepared at the viewing angles they'll actually meet — poster distance and thumbnail size.
3. **Covered-logo pass.** Cover names and logos, then fill in the audit grid. Note where the distinctiveness lives.
4. **Critique.** Run the four steps of the Critical Response Process, with the deck's three questions as your step 2. Record interpretations, not preferences.
5. **Revise.** Change the piece to address the most important observed misunderstanding. Change one thing if you can, so you know what fixed it.
6. **Accessibility check, then retest.** Bring forward one check from Week 07, report the first result, fix it, and report the retest. Then rerun the critique questions with new responders.

The deck is blunt about step 6: a stronger visual idea does not excuse a barrier to reading or action. Close crops and photographic backgrounds — exactly the moves that make Direction B distinctive — are also where text-over-image contrast tends to fail.

### Worked example: the accessibility retest

**The problem.** The revised graphic sets the headline and event details in white text over the photograph. Check the contrast from Week 07, report the result, fix it and retest.

**Step 1 — Find the worst case.** Text over a photo doesn't have one background; it has many. Measure the lightest area behind the letters, because that's where contrast is lowest. Suppose the soil and pot behind the details line include a light gray area around `#B0B0B0`.

**Step 2 — First result.** Using the WCAG formula from Week 05, white against `#B0B0B0` gives **2.17:1**. That fails 4.5:1 for normal text, and it also fails the 3:1 allowance for large text.

**Step 3 — Fix.** Place a 50% black scrim — a semi-transparent dark layer — behind the text block. With a browser's default blending, half-black over `#B0B0B0` produces about `#585858`. (This is one of the techniques WCAG itself documents for text over images: darken or fog the area behind the letters so every part of every letter keeps its contrast.)

**Step 4 — Retest.** White against `#585858` gives **7.11:1**. It passes for normal text, with room to spare. As a second check, make sure the event details also exist as real text on the sign-up page and, when not already available as adjacent text, in the image’s text alternative, so nobody depends on reading pixels to find the time and place.

**Sanity check.** Did the fix damage the distinctive idea? The scrim sits behind the text block only; the sensor, the soil and the phone are untouched. The decision survived; the barrier didn't. ✓

**Report it the way the deck asks:** check (text-over-image contrast), first result (2.17:1, fail), change (50% black scrim behind text), retest (7.11:1, pass).

### The critique record

A single sheet keeps the whole critique honest:

| Step | What you recorded |
| --- | --- |
| Decision sentence | What this says that a generic version can't |
| Covered-logo audit | Which of subject, crop, hierarchy, voice, point of view and palette differ |
| Viewing conditions | Distance and size for each board; computed x-height angle |
| Interpretations | Expected event, next action, what made it recognizable — per responder |
| Observed misunderstanding | The single most important misreading |
| Revision | The one change made in response |
| Accessibility check | Check, first result, change, retest |
| Retest interpretations | Same three questions, new responders |


## Chapter summary

You can now explain why so much visual work looks alike without blaming anyone for it. Stock search, templates and generators all concentrate choices around probable options, and you can calculate that concentration with a simple model: under plausible assumptions, around four in ten picks land on the same ten images, and a room of thirty designers produces about a dozen collisions where uniform choice would produce almost none. You can run the covered-logo test, find where a piece's distinctiveness actually lives, and tell the difference between a familiar control that should stay conventional and a familiar message that's wasting the audience's attention. You can set up a fair comparison by matching viewing angles rather than file sizes, run a critique that collects interpretations rather than preferences, revise to fix an observed misunderstanding, and prove with a measured retest that the stronger idea didn't create a barrier.

**The one idea that matters most:** distinctiveness starts with a decision about what this artifact says that a generic one cannot. Without that decision, every tool will produce something reasonable and interchangeable.

**The mistake to watch for:** treating the critique as a vote. "Which do you like?" produces a winner and no information. "What did you expect, and what would you do next?" produces a misunderstanding you can fix.

**The Feynman test:** you should be able to explain to a classmate why thirty careful designers end up with the same photograph — with the model on a whiteboard — and then show them, on their own poster, the one decision that would make it point back to them.

## Connections forward

This week's critique asked whether your work is recognizably yours. Week 09 asks whether it's credible. The two questions pull against each other in a way worth seeing now. A generic stock photo makes almost no claims; it's forgettable, but it rarely misleads. A distinctive image makes claims. A close view of your prototype working implies that it works. A phone notification beside the sensor implies the feature exists. The more specific and distinctive your visual decision, the more it promises — and the more it has to be true.

So bring your revised midterm piece forward with one more column for your critique record: for every element that makes it distinctive, write down what it claims. Next week you'll check whether you can support each claim.

## Sources and further reading

- Arend Hintze, Frida Proschinger Åström and Jory Schossau, "Autonomous language-image generation loops converge to generic visual motifs," *Patterns* (Cell Press), December 19, 2025. [https://doi.org/10.1016/j.patter.2025.101451](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12827715/)
- Anil R. Doshi and Oliver P. Hauser, "Generative AI enhances individual creativity but reduces the collective diversity of novel content," *Science Advances* 10, no. 28 (2024). [https://doi.org/10.1126/sciadv.adn5290](https://pmc.ncbi.nlm.nih.gov/articles/PMC11244532)
- Carrie Frye, "Women Laughing Alone on the Internet," *Flaming Hydra*, issue 132 (on the 2011 Hairpin post). [https://flaminghydra.com/issue-132/](https://flaminghydra.com/issue-132/)
- E. H. Simpson, "Measurement of Diversity," *Nature* 163 (1949): 688.
- Jenni Romaniuk, *Building Distinctive Brand Assets* (Oxford University Press, 2018).
- Mark Ritson, on distinctive brand assets and Romaniuk's fame and uniqueness criteria, *The Drum*, October 2025. [https://www.thedrum.com/news/2025/10/06/mark-ritson-we-know-what-distinctive-marketing-looks-now-let-s-agree-what-call-it](https://www.thedrum.com/news/2025/10/06/mark-ritson-we-know-what-distinctive-marketing-looks-now-let-s-agree-what-call-it)
- "The Revolution Will Not Be Serifised: Why Every Luxury Brand's Logo Looks the Same," *The Business of Fashion*. [https://www.businessoffashion.com/opinions/luxury/the-revolution-will-not-be-serifised-why-every-luxury-brands-logo-looks-the-same-burberry-balmain-balenciaga/](https://www.businessoffashion.com/opinions/luxury/the-revolution-will-not-be-serifised-why-every-luxury-brands-logo-looks-the-same-burberry-balmain-balenciaga/)
- "Normcore Inferno," *Eye* magazine, Autumn 2019. [https://eyemagazine.com/feature/article/normcore-inferno](https://eyemagazine.com/feature/article/normcore-inferno)
- "Burberry reverts to its roots under new creative officer Daniel Lee," *Design Week*, February 2023. [https://www.designweek.co.uk/issues/6-february-10-february-2023/burberry-new-logo-daniel-lee/](https://www.designweek.co.uk/issues/6-february-10-february-2023/burberry-new-logo-daniel-lee/)
- "Beyond the sans serif: how type can move on from 'blanding'," D&AD, October 2025. [https://www.dandad.org/insights/features/beyond-sans-serif-how-type-can-move-blanding-awards-insights](https://www.dandad.org/insights/features/beyond-sans-serif-how-type-can-move-blanding-awards-insights)
- Jakob Nielsen, "Jakob's Law of the Internet User Experience." [https://jakobnielsenphd.substack.com/p/jakobs-law](https://jakobnielsenphd.substack.com/p/jakobs-law)
- Gordon E. Legge and Charles A. Bigelow, "Does print size matter for reading? A review of findings from vision science and typography," *Journal of Vision* 11, no. 5 (2011). [https://pmc.ncbi.nlm.nih.gov/articles/PMC3428264](https://pmc.ncbi.nlm.nih.gov/articles/PMC3428264)
- Liz Lerman, Critical Response Process. [https://lizlerman.com/critical-response-process](https://lizlerman.com/critical-response-process)
- Liz Lerman and John Borstel, *Critique Is Creative: The Critical Response Process in Theory and Action* (Wesleyan University Press, 2022).
- W3C, Technique G18: Ensuring a contrast ratio of at least 4.5:1 between text and background (including text over images). [https://www.w3.org/WAI/WCAG22/Techniques/general/G18.html](https://www.w3.org/WAI/WCAG22/Techniques/general/G18.html)

## From lecture to lab

The [Week 8 Madison lab](../../../labs/08-midterm-defense.md) uses a saved Jung AI result to practice the same test: can a reviewer restate what a design demonstrates and what it does not? The critique exercises are in the lab. The worked examples above stay in the textbook.

## Separate class materials

[Existing lab slides](../../../spring-2027/part-b/week-08-art-direction-comparison-and-midterm-critique-neu.html) · [Lab handout](../../../spring-2027/handouts/08.html)
