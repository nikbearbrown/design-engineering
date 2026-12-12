# Week 05 · Visual hierarchy and composition

[Design lecture chapters](README.md) · [Previous](04-brand-voice-and-storytelling.md) · [Next](06-color-typography-and-logos.md)

**Lecture source:** Nina Harris, *Mastering 12 Design Principles*. Chapter adaptation; worked examples are teaching examples unless noted.

## Decide what someone should notice first

Imagine a student submitting a final project a few minutes before the deadline. This is a teaching scenario, not a reported incident, but you've probably lived some version of it. The page loads with a tall purple course banner, a side menu, three paragraphs of instructions, a file field and a large blue Submit button. The student chooses a file. A moment later, a line of small red text appears under the file field: the upload failed. The student doesn't see it. The file name is still sitting in the field, the big blue button is still waiting, and the student clicks it, sees the page change, closes the laptop and goes to bed.

Here's the puzzle. The page *told* them. Nobody can say the information was missing; it was on the screen, in red, right under the field they had just used. So why didn't it reach them?

Because being present isn't the same as being noticed. The failure message was outranked. The banner was bigger, the button was louder, the instructions were longer, and the one sentence that mattered most was the quietest thing on the page. The page didn't lack information. It lacked order.

A composition gives the eye an order. If every object has a bright color, a heavy weight or its own box, none reliably stands out. So the work starts before any styling: decide what the person is here to do, what they need to know before doing it, and what they can read later. Then use scale, contrast, placement and space to communicate that order without anyone having to explain it.

What happens when a page doesn't impose an order? The eye uses its own default. Nielsen Norman Group identified one of those defaults in eyetracking research in 2006: when people read content on web pages, their fixations piled up along the top and down the left edge in a rough F shape. When they revisited the pattern in 2017, they found it still held on desktop and on mobile — and they described it as bad for users and for businesses, something good design prevents rather than something to design for. They also described other patterns, including what they called layer-cake scanning: eyes jumping from heading to heading and skipping the text between. In other words, the F is roughly what attention does when the page gives it no ranking. Hierarchy replaces the default with a decision.

This chapter teaches you to make that decision and then to check that the page actually communicates it.

### What you'll be able to do

By the end of this chapter, you can:

- **Rank** the content of a screen by what the person is there to do, what they need first and what can wait — separately for each state the screen can be in.
- **Express** a ranking with scale, contrast, placement and space, and **calculate** the WCAG contrast ratio of two colors from their hex values to predict which elements survive a grayscale test.
- **Group** content with proximity and alignment, and **set** spacing so the gaps between groups are larger than the gaps within them.
- **Verify** that a page's underlying reading order matches its visual order, and **repair** a layout in which CSS reorders content.
- **Run** a first-notice and next-action test on competing layouts and **record** interpretations rather than preferences.
- **Critique** the rule of thirds, the 60–30–10 color heuristic and visual balance as starting points with stated limits, not as success criteria.

### What you need coming in

Weeks 01 through 04. Week 02's habit — *draw what people see, not who owns what* — comes back almost immediately, and Week 04's work on voice matters every time a screen needs words, including error messages. One section reads a short piece of HTML and CSS; you don't need to write web code, but you should be able to follow markup. The only math is arithmetic and one exponent.

Weeks 01–04 were about what you say and who you say it to. This week is about the order in which a person meets it. Week 06 takes the levers you'll learn here — especially contrast — and adds hue, type and marks.

## Rank before you style

### Attention is serial, so the page has to choose

At any instant, your eyes fixate on one small region of a page. Everything else is periphery. A page with twenty elements will be read in *some* sequence whether or not anyone designed one. Visual hierarchy is the practice of choosing that sequence on purpose and then expressing it through visual weight, so that the element the person needs first is the one their eyes land on first.

That means hierarchy is a ranking before it's a look. Nina's deck gives you the ranking questions, and they come from the person's task:

1. **What is the person here to do?** The action that ends the visit successfully.
2. **What do they need to know before doing it?** The evidence that makes the action safe.
3. **What can they read later?** Everything else — useful, but not on the critical path.

Notice who's missing from those questions: the organization. The course that owns the submission page would like you to see its banner. The department would like you to find its side menu. Those are ownership reasons, and in Week 02 you learned to distrust the ownership drawing when the question is what a person will do. The ranking comes from the task.

Why rank first instead of styling and adjusting? Because every visual lever works by *difference*. A heading is big only compared to body text. A button is loud only compared to its neighbors. Contrast, as you'll see shortly, is literally a ratio. If you style elements one at a time, each one gets designed to look important on its own, and the page drifts toward weight inflation — the visual version of grade inflation. When everything is bold, bold carries no information. Ranking first gives you a budget: a short list of things that get to be loud, and permission for everything else to be quiet.

### Worked example: ranking the submission page

**The problem.** Rank every element of the project submission page in its default state — the student has arrived, nothing has been uploaded yet.

**What's given (teaching example).** The page contains: a course banner, a side menu, the project name, three paragraphs of instructions, a link to the rubric, the deadline, a file field, an Upload button, a Submit button, a help link and the submission state ("Not submitted").

**What's being asked.** Not "which elements matter?" — they all matter to someone. The question is the order in which *this* person, doing *this* task, needs them.

**Step 1 — Find the task.** A student opens this page to find the deadline, see whether a file has uploaded, and finish submitting. The visit succeeds when the right file is submitted before the deadline.

**Step 2 — Place each element by its job.**

| Element | Tier | Its job for this person |
| --- | --- | --- |
| Submission state | 1 · here to do | Tells them where they are in the task |
| Next available action (Upload, then Submit) | 1 · here to do | Moves the task forward |
| Project name | 2 · need first | Confirms this is the right assignment |
| File name and size | 2 · need first | Proves which file they're about to submit |
| Deadline | 2 · need first | Tells them how much time they have to fix a mistake |
| Instructions, rubric link | 3 · later | Useful before starting the project, not at submission time |
| Help link | 3 · later | Needed only if something goes wrong |
| Course banner, side menu | 3 · later | Orientation and navigation; not part of this task |

**Step 3 — Check dependencies.** Ask: if the student saw *only* Tier 1, could they succeed? They could press the button — but they might submit the wrong file. That means the file name has to sit right next to the action, because it's the evidence for it. The deadline belongs with the file for the same reason: together they answer "is this the right thing, and do I have time to change it?" That's why Nina's revised layout places the file and the deadline together.

**Step 4 — Turn the ranking into an arrangement.** The revised layout starts with the project name and the submission state, puts the file and the deadline together, and gives the next available action priority. Notice that the project name comes *first in sequence* but isn't the *heaviest* element. Reading order and visual weight are different dials. The name is a small, quiet anchor at the top; the state and the action carry the weight.

**Sanity check.** Compare the ranking with the original layout. The largest element on the original page — the banner — is Tier 3. The second largest — the instructions — is Tier 3. The ranking predicts that a hurried student will have to fight through two Tier 3 elements before reaching anything in Tier 1, which is exactly the failure in the opening scenario. ✓

**The general lesson.** Rank by task dependency — what has to be known before what can be done — not by how much each element matters to the people who made the page.

*[Figure 1 brief](figures/05-visual-hierarchy-and-composition.md#f01).*
### Where this goes wrong

People treat hierarchy as a font-size question. Size is one lever out of four; a page can have a perfect type scale and still bury the one thing that matters under a louder color or a better position.

People rank once and assume the ranking holds. A screen has states — empty, in progress, failed, done — and the ranking can change completely between them. You'll see that in the last part of this chapter.

And people rank by committee. If the ranking comes from asking every stakeholder what's important, every stakeholder says their thing, and you're back to everything being loud. The ranking has to come from the task, and someone has to own it.

## Four levers: scale, contrast, placement, space

Once you have a ranking, you express it with visual weight — how strongly an element pulls the eye. Four levers do most of the work.

**Scale.** Larger elements carry more weight. The lever works by steps: a clear jump in size reads as a change in level, while a tiny difference reads as an accident. That's why designers build type scales with a fixed ratio between steps — so each level is unmistakably different from its neighbors.

**Contrast.** An element that differs strongly from its surroundings in lightness pulls the eye. This is the most measurable lever, and the next worked example measures it.

**Placement.** Position changes weight. In left-to-right reading contexts, the top and the left get attention early — the F-pattern research is partly a record of that. Position relative to the frame matters too: an element alone near an edge or a corner behaves differently from the same element in a crowd.

**Space.** Empty space around an element isolates it, and isolation adds weight. A small button with generous space around it can outweigh a large block that's packed into its surroundings.

### Contrast you can calculate

Lightness contrast is the lever that most reliably survives everything — glare, small screens, printing, color-vision differences. It's also the one you can compute exactly, because the Web Content Accessibility Guidelines (WCAG) define it.

Start with **relative luminance**, $L$: how bright a color is, on a scale from 0 (black) to 1 (white). For a color given as red, green and blue values from 0 to 255:

1. Divide each channel by 255 to get a value $c$ between 0 and 1.
2. Undo the screen's brightness encoding (the *gamma*). If $c \le 0.04045$, the linear value is $c / 12.92$. Otherwise it's
$$\left(\frac{c + 0.055}{1.055}\right)^{2.4}$$
3. Weight the three linear channels by how sensitive the eye is to each:
$$L = 0.2126\,R + 0.7152\,G + 0.0722\,B$$

Green gets most of the weight because human vision is most sensitive to it; blue gets very little. (If you see 0.03928 instead of 0.04045 in older material, that's the value from before a May 2021 correction to the WCAG definition; the guidelines note it makes no practical difference.)

The **contrast ratio** between two colors compares their luminances, with the lighter one on top:

$$\text{contrast} = \frac{L_{\text{lighter}} + 0.05}{L_{\text{darker}} + 0.05}$$

The ratio runs from 1:1 (no difference) to 21:1 (black on white). The 0.05 accounts for ambient light reflecting off a real screen. WCAG's minimum for normal-size text is 4.5:1, and 3:1 for large text (about 24 CSS pixels, or about 18.5 pixels if bold). The thresholds are not to be rounded: 4.499:1 fails.

Why does the field measure lightness rather than hue? Because people perceive color in many different ways, while luminance contrast works across most of them; the WCAG documentation makes this argument directly. A hierarchy built on lightness differences is a hierarchy most people can see. A hierarchy built on hue alone — "the red one is the urgent one" — depends on everyone perceiving red the way you do. WCAG's Use of Color criterion makes the same point as a rule: color can't be the only visual means of conveying information.

### Worked example: the grayscale audit, with numbers

**The problem.** Nina's deck suggests printing or screenshotting the competing layouts in grayscale. Predict, by calculation, what the grayscale version of the original layout will show — and explain why the student missed the failure message.

**What's given (teaching example).** On a white background (`#FFFFFF`):

- Course banner: purple `#6D28D9` with white text, full width, tall
- Body text: gray `#6B7280`
- Submit button: blue `#2563EB` with white text
- Upload failure message: red `#EF4444` text at normal size, one line, under the file field

**Step 1 — Compute the luminance of the failure message.** `#EF4444` is red 239, green 68, blue 68.

- Red: $239/255 = 0.9373$. That's above 0.04045, so the linear value is $((0.9373 + 0.055)/1.055)^{2.4} = 0.8632$.
- Green and blue: $68/255 = 0.2667$, giving a linear value of $0.0578$ each.
- $L = 0.2126(0.8632) + 0.7152(0.0578) + 0.0722(0.0578) = 0.1835 + 0.0413 + 0.0042 = 0.2290$.

**Step 2 — Compute its contrast against white.** White has $L = 1$.

$$\frac{1 + 0.05}{0.2290 + 0.05} = \frac{1.05}{0.2790} = 3.76$$

So the failure message has a contrast ratio of 3.76:1. For normal-size text, that's below the 4.5:1 minimum.

**Step 3 — Compute the rest the same way.** (The full channel arithmetic is the same procedure; the results:)

| Element | Color | Luminance $L$ | Contrast with white |
| --- | --- | --- | --- |
| Course banner | `#6D28D9` | 0.0978 | 7.10:1 |
| Submit button | `#2563EB` | 0.1532 | 5.17:1 |
| Body text | `#6B7280` | 0.1672 | 4.83:1 |
| Upload failure message | `#EF4444` | 0.2290 | 3.76:1 |

**Step 4 — Read the table as a ranking.** In grayscale, lightness is all that's left. The failure message is the *lightest* text on the page — lighter even than the ordinary body text, and nearly indistinguishable from it (the two differ by only 1.28:1). Combine that with size and placement: the banner is the darkest *and* largest element and sits at the top; the button is dark and large; the failure message is small, light and low on the page. In grayscale, the page's ranking runs banner, button, body text, failure message — the exact reverse of the ranking the failure state needs.

**Step 5 — Fix it.** Change the message from a line of red text into a region: dark red text `#B91C1C` on a light red tint `#FEF2F2`, which computes to 5.91:1 and passes; add an icon and a plain-language heading ("Upload failed — your file was not received"); move the region to the top of the main column, directly under the state; and make it the largest text in that column. Now lightness, size, position and isolation all point at the same element.

**Sanity check.** Does the arithmetic agree with intuition? Bright red *feels* urgent, so the result is surprising at first — but that feeling comes from hue, and hue is exactly what a grayscale test removes. Pure, saturated reds and oranges tend to be mid-light in luminance; the red channel carries only about a fifth of the weight in the formula. Our calculation says the red text is lighter than the mid-gray body text, and squinting at the color version confirms it: the red line fades into the paragraph texture. ✓

**The general lesson.** A color that shouts in hue can whisper in luminance. Any element whose rank depends on its hue alone will lose its rank for some of your viewers, and the grayscale test is a cheap way to find out which elements those are. (A grayscale screenshot uses its own conversion formula, so its grays won't match these numbers exactly; the ranking, though, generally holds.)

*[Figure 2 brief](figures/05-visual-hierarchy-and-composition.md#f02).*
### Balance, thirds and 60–30–10: useful starting points

**Balance.** Visual balance means distributing weight with intent, and it doesn't have to be symmetrical. Rudolf Arnheim's *Art and Visual Perception* (1954) built the influential model: elements carry visual weight depending on properties like position, size, color and isolation, and a composition balances like a lever around its center. A small, dark, isolated element far from the center can balance a large, light mass near it. That's the mechanism behind the deck's example of a small high-contrast action balancing a much larger quiet area.

Be honest about the evidence, though. When researchers have tested Arnheim's account directly, the results have been mixed: a 2011 study by McManus, Stöver and Kim found that the detailed predictions of the Arnheim–Ross theory didn't hold up in their experiments, and a 2012 study on multi-object pictures found no evidence of a preference for balance at all. Balance is a useful working tool for distributing attention. It isn't a proven law that balanced pages please people more.

**The rule of thirds.** The expression was first written down by the English engraver John Thomas Smith in *Remarks on Rural Scenery* (1797), extending a remark by Sir Joshua Reynolds about proportions of light and dark in painting. Smith's rule was about proportion — roughly two parts to one, of shadow to light or of sky to land — rather than about placing subjects where gridlines cross; that usage developed later. As a starting point, it does one useful thing: it pushes a focal element off dead center, which creates direction and leaves room for the eye to move.

**The 60–30–10 heuristic.** It comes from interior design: about 60% of a space in a dominant color, 30% in a secondary color and 10% in an accent. I couldn't trace it to a documented originator; it circulates as a rule of thumb. Translated to an interface, its most useful idea is the *accent budget*. If the 10% accent is your strongest pull on attention, then the brand banner, the primary action and the error message can't all draw from it. Spend the accent on Tier 1.

All three are starting points for composition, not success criteria. A page can follow the rule of thirds, hit 60–30–10 exactly, balance perfectly — and still bury the failure message. Success is measured by whether people notice the right thing and know what to do, and that takes a test, not a ratio.

### Where this goes wrong

People assume red means urgent. Red is a hue; urgency on a page comes from weight. As the worked example showed, a red line can be the lightest thing on the screen.

People treat a passing contrast ratio as good hierarchy. The 4.5:1 threshold is a floor for *legibility*. Text at 5:1 and text at 17:1 both pass; only one of them dominates. Ranking comes from the differences between elements, not from clearing a minimum.

And people mistake centering for balance. Centering everything removes direction: nothing is placed relative to anything else, so the eye has no path. Asymmetric layouts often rank better because they have somewhere to send the eye.

## Grids, proximity and reading order

The levers set how much weight each element carries. They don't, by themselves, say which elements belong together. That's the job of grouping, alignment and the grid — and, underneath them all, the order of the document itself.

### Proximity: space is a statement about relationships

Max Wertheimer's 1923 paper on how perception organizes forms opened with the factor of proximity: elements that are near each other are seen as a group. (Friedrich Schumann had described grouping by proximity earlier, in 1900; Wertheimer's paper is the one that made the grouping principles famous.) A row of evenly spaced dots reads as a row; move some of them closer together and the row breaks into pairs, with no other change.

That gives you the deck's rule in mechanical form: **put more space between groups than inside them.** If the gap between the file name and the deadline equals the gap between the deadline and the instructions, the eye has no way to tell which pair belongs together. Make the inside gap small and the outside gap large and the grouping becomes visible before anyone reads a word.

There's no official ratio, but a workable starting point for this course's exercises is to make the gap between groups at least three times the gap within them — for instance, 8 pixels between items in a group and 24–32 pixels between groups. Then test it and adjust.

### Boxes are grouping too — which is why they compete

Vision researchers later added a principle the early Gestalt list didn't include: **common region**. Elements enclosed in the same bounded area — a box, a card, a tinted panel — are seen as a group. It's powerful, and that's the problem. Each border adds edges, and edges are high-contrast lines. If every element gets its own box, every element becomes a group of one, and the borders themselves become the loudest thing on the page. That's the deck's warning about giving every object its own box. Reserve enclosure for groups that need to read as one thing, and let proximity do the rest.

### The grid: making the decision repeatable

Nina's deck treats a grid as a way to make relationships visible. Josef Müller-Brockmann's *Grid Systems in Graphic Design* (1981) is the classic statement of the idea: a grid is a system of columns, margins and intervals that lets a designer place elements according to consistent rules rather than case-by-case judgment.

Two things follow. First, **alignment**: elements that share an edge seem related, because the shared edge forms an implied line connecting them. Align related elements to common edges and the relationship shows up without a box. Second, **repeatability**: once you've decided where the state, the file group and the action go, a grid puts them in the same place on every submission page in the course, so a student who learned the page once can find things on the next one without searching.

What a grid is *not* is a mandate for equal blocks. A twelve-column grid permits a status region that spans all twelve columns and a help link that occupies two. The grid makes the decision repeatable; it doesn't make every block equally important.

### Reading order: the order underneath the picture

Here's the part that design tools hide. A web page has two orders: the visual order you see, and the order of the document's source — the sequence of elements in the HTML. Screen readers read in source order. Keyboard users tab through in source order. CSS grid and flexbox can rearrange the visual order without touching the source order at all.

WCAG treats this as a basic (Level A) requirement. Its Meaningful Sequence criterion says that when the order of content affects its meaning, a correct reading sequence has to be determinable from the code; its Focus Order criterion asks that keyboard focus move in an order that preserves meaning. The relevant WCAG technique is direct about the fix: make the DOM order match the visual order. That's the deck's point that a visual grid or a motion effect can't substitute for a sensible underlying order.

### Worked example: regrouping the page and fixing its order

**The problem.** Group the revised layout's content and make sure its source order matches its visual ranking.

**Step 1 — Group by job.** From the ranking: one group for orientation (project name, state); one group for evidence (file name and size, deadline); one action; then the later material. Inside the evidence group, gaps of 8 pixels; between groups, 32.

**Step 2 — Find the order bug.** Suppose a developer built the revised layout by keeping the original HTML and moving things with CSS grid:

```html
<main class="submit-page">
  <header class="course-banner">Course banner</header>
  <nav class="side-menu">…</nav>
  <section class="instructions">…three paragraphs…</section>
  <section class="status">Project 3 · Not submitted</section>
  <section class="evidence">report.pdf · 2.1 MB · Due Friday 11:59 p.m.</section>
  <button class="primary">Upload</button>
</main>
```

```css
.submit-page {
  display: grid;
  grid-template-areas:
    "status   status"
    "evidence evidence"
    "action   action"
    "banner   banner"
    "menu     instructions";
}
.status       { grid-area: status; }
.evidence     { grid-area: evidence; }
.primary      { grid-area: action; }
.course-banner{ grid-area: banner; }
.side-menu    { grid-area: menu; }
.instructions { grid-area: instructions; }
```

On screen, this looks exactly like the revised layout: status first, evidence next, action next. But a screen reader starts at the banner, reads through the navigation menu and all three paragraphs of instructions, and only then reaches the state and the Upload button. A keyboard user has to tab through every menu link before reaching the action. The visual hierarchy was fixed; the actual hierarchy, for these users, was not.

**Step 3 — Fix the source, not the paint.** Put the HTML in ranking order and let CSS handle the look:

```html
<main class="submit-page">
  <section class="status">Project 3 · Not submitted</section>
  <section class="evidence">report.pdf · 2.1 MB · Due Friday 11:59 p.m.</section>
  <button class="primary">Upload</button>
  <details class="instructions"><summary>Read instructions</summary>…</details>
</main>
<!-- Banner and navigation live in the site header and sidebar,
     which come before <main> and can be skipped with a "Skip to main content" link. -->
```

**Sanity check.** Turn CSS off, or tab through the page, or listen to it with a screen reader. The sequence you get — state, evidence, action, instructions — should match the visual ranking. If you have to explain to someone why the order is different when the styles are off, the order is wrong. ✓

**The general lesson.** Visual hierarchy is a presentation of an order. If the order isn't in the document, the presentation is a costume.

### Where this goes wrong

People draw grids and then fill every cell, because empty cells look unfinished. Empty space between groups is doing grouping work; filling it erases the groups.

People box everything to "organize" a page. See common region: the boxes multiply until they're the loudest thing on the screen.

And people fix layouts visually with CSS reordering because it's faster than rewriting the markup. It's faster for the person writing the CSS, not for the person using a screen reader.

## Putting it together: one screen, several states

Now combine all three ideas on the complete submission screen. The most important lesson in the deck's worked example is in its last sentence: if an upload fails, that state has to outrank the normal submit action — otherwise good hierarchy in the default state hides the most important information in the error state.

A screen isn't one composition. It's a set of compositions, one per state, sharing a layout. The ranking has to be done for each.

| State | What the person is here to do | Tier 1 on screen | What gets demoted |
| --- | --- | --- | --- |
| Not started | Upload a file | State + Upload | Instructions collapse |
| Uploading | Wait, then confirm | Progress + file name | Upload button disabled |
| **Upload failed** | **Find out what happened and retry** | **Failure message + Retry** | **Submit is unavailable** |
| Ready to submit | Confirm the file, submit | File + deadline + Submit | Upload becomes "Replace file" |
| Submitted | Confirm it worked | Confirmation + timestamp + file name | All actions recede |

Look at the failed row. In the default state, the strongest element is the primary action. In the failed state, the strongest element is the *message*, and the action changes from Submit to Retry. A design that keeps Submit as the loudest element in every state — because "it's the primary action" — has ranked once and stopped.

### Worked example: the failed state, built to outrank

**The problem.** Design the upload-failed state so that it outranks everything else visually, in reading order and for assistive technology.

**Visually.** Use the fixed region from the grayscale audit: dark red on a light tint at 5.91:1, an icon, a heading-sized first line, positioned directly under the project name — the top of the main column. The Retry button becomes the primary action; Submit is removed or disabled until a file is actually received.

**Words.** Week 04 applies here. "Error 413" tells the student nothing. A message that says what happened, what it means for them and what to do next — "Upload failed — your file was not received. Files must be under 50 MB. Choose a smaller file and try again." — meets WCAG's Error Identification criterion, which asks that an automatically detected error be identified and described in text. (The 50 MB limit is part of the teaching example.)

**Reading order and announcement.** Put the message first in the main content, and make sure it's announced when it appears rather than waiting for someone to stumble on it. WCAG's Status Messages criterion asks that status changes like this be conveyed to assistive technology without moving focus, and the standard way to do that for an error is an ARIA alert region that receives the message when the failure happens:

```html
<div class="upload-error" role="alert">
  <h2>Upload failed — your file was not received</h2>
  <p>Files must be under 50 MB. Choose a smaller file and try again.</p>
</div>
<button class="primary">Retry upload</button>
```

**Sanity check.** Run every channel against the original scenario. Visually: the failure region is the darkest, largest, highest element in the main column. In grayscale: 5.91:1 against its tint, inside a region that contrasts with the page. In reading order: first. For a screen reader user: announced the moment it appears. For the hurried student: there's no Submit button to click while the file is missing. Every path that let the original student miss the failure is closed. ✓

*[Figure 3 brief](figures/05-visual-hierarchy-and-composition.md#f03).*
### Testing: record interpretation, not preference

Ranking, levers and order are all predictions. The test is where you find out whether they're true. Nina's deck gives the core of the method; here it is as a protocol you can run in fifteen minutes.

1. **Prepare.** Print or screenshot both competing layouts — and each important state of each — in grayscale.
2. **First notice.** Show one layout to someone who hasn't seen it, briefly, then take it away. Ask them to point to the first thing they noticed.
3. **Next action.** Show it again and ask them to name the next action without prompting. Don't ask "would you click Submit?" — that hands them the answer.
4. **Check the underlying order.** Separately, tab through the built page or listen to it with a screen reader. Write down the sequence you get.
5. **Change one thing.** Change a single hierarchy decision — move the message, darken it, enlarge the action — and repeat the test with a *new* viewer. Someone who has already seen the page knows where everything is; their first-notice answer is no longer a first notice.
6. **Record what they understood.** Write down the interpretation, not just the preference. "I like B better" tells you almost nothing. "In A, I thought the file had uploaded" tells you exactly what's broken.

A recording sheet makes the difference concrete:

| Viewer | Layout | State | First noticed | Stated next action | Matches the ranking? | What they thought the page meant |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | A | Failed | Course banner | "Click Submit" | No | "Looks like it's ready to go" |
| 2 | B | Failed | Red region | "Try a smaller file" | Yes | "It didn't take my file" |

(Those two rows are illustrations of how to fill in the sheet, not results.) Be honest about what a test like this is. Five classmates aren't a study, and the result doesn't prove that layout B is better for everyone. It's a check: it tells you whether your ranking survives contact with eyes that aren't yours. When it doesn't, the interpretation column tells you why.

## Chapter summary

You can now take a screen apart in the order that matters. You start with a ranking, built from the person's task: what they're here to do, what they need first, what can wait. You can express that ranking with four levers — scale, contrast, placement and space — and you can calculate the lever people most often get wrong, contrast, from hex values with the WCAG formula, which lets you predict what survives a grayscale test before you print anything. You can use proximity, alignment and a grid to make relationships visible, with more space between groups than inside them and enclosure kept for groups that need it. You can check that the document's source order carries the same ranking as the picture. And you can rank each state of a screen separately and test a layout by recording what people understood, not what they preferred.

**The one idea that matters most:** hierarchy is a ranking before it's a look. Every lever works by difference, so if you don't decide what's first, the levers can't say it.

**The mistake to watch for:** ranking only the default state. A layout that's perfect when everything works can bury the one message that matters when something fails — and the failure state is the one where the person most needs the page to be clear.

**The Feynman test:** you should be able to explain to a classmate, with a calculator and a grayscale printout, why a bright red error message disappeared on a page that technically displayed it — and then fix the page so that the message wins in color, in grayscale, in reading order and for a screen reader.

## Connections forward

This chapter deliberately worked in grayscale. Luminance was the only part of color you needed, because it's the part that carries rank for nearly everyone. Week 06 brings back everything this chapter set aside: hue, typography and logos. You'll find that the accent budget from 60–30–10 becomes a real decision about which color a brand reserves for action, that a type scale is the scale lever made systematic, and that a logo is a small composition with its own hierarchy problem — it has to hold its rank at sixteen pixels and at billboard size.

Bring your contrast calculations forward. When Week 06 asks you to choose brand colors, the first question about any candidate won't be whether it looks good. It'll be what rank it can carry.

## Sources and further reading

- Kara Pernice, "F-Shaped Pattern of Reading on the Web: Misunderstood, But Still Relevant (Even on Mobile)," Nielsen Norman Group, 2017. [https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/](https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/)
- Jakob Nielsen, "F-Shaped Pattern for Reading Web Content" (original 2006 study), Nielsen Norman Group. [https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content-discovered/](https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content-discovered/)
- W3C, WCAG 2.2 definition of relative luminance. [https://www.w3.org/WAI/WCAG22/Understanding/relative-luminance.html](https://www.w3.org/WAI/WCAG22/Understanding/relative-luminance.html)
- W3C, Understanding SC 1.4.3 Contrast (Minimum). [https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)
- W3C, Understanding SC 1.3.2 Meaningful Sequence. [https://www.w3.org/WAI/WCAG22/Understanding/meaningful-sequence.html](https://www.w3.org/WAI/WCAG22/Understanding/meaningful-sequence.html)
- W3C, Technique C27: Making the DOM order match the visual order. [https://www.w3.org/WAI/WCAG21/Techniques/css/C27.html](https://www.w3.org/WAI/WCAG21/Techniques/css/C27.html)
- W3C, Understanding SC 3.3.1 Error Identification. [https://www.w3.org/WAI/WCAG22/Understanding/error-identification](https://www.w3.org/WAI/WCAG22/Understanding/error-identification)
- Adrian Roselli, "Source Order Matters," 2015. [https://adrianroselli.com/2015/09/source-order-matters.html](https://adrianroselli.com/2015/09/source-order-matters.html)
- Max Wertheimer, "Laws of Organization in Perceptual Forms" (1923), translated in W. Ellis, *A Source Book of Gestalt Psychology* (1938). [https://psychclassics.yorku.ca/Wertheimer/Forms/forms.htm](https://psychclassics.yorku.ca/Wertheimer/Forms/forms.htm)
- Johan Wagemans et al., "A Century of Gestalt Psychology in Visual Perception: I. Perceptual Grouping and Figure–Ground Organization," *Psychological Bulletin* 138, no. 6 (2012). [https://pmc.ncbi.nlm.nih.gov/articles/PMC3482144](https://pmc.ncbi.nlm.nih.gov/articles/PMC3482144)
- Rudolf Arnheim, *Art and Visual Perception: A Psychology of the Creative Eye* (University of California Press, 1954; revised 1974).
- I. C. McManus, Katharina Stöver and Do Kim, "Arnheim's Gestalt Theory of Visual Balance," *i-Perception* 2, no. 6 (2011). [https://pmc.ncbi.nlm.nih.gov/articles/PMC3485801](https://pmc.ncbi.nlm.nih.gov/articles/PMC3485801)
- "Aesthetic preference for spatial composition in multiobject pictures," *i-Perception* 3, no. 1 (2012). [https://pmc.ncbi.nlm.nih.gov/articles/PMC3485813/](https://pmc.ncbi.nlm.nih.gov/articles/PMC3485813/)
- John Thomas Smith, *Remarks on Rural Scenery* (1797). [https://archive.org/details/remarksonruralsc00smit](https://archive.org/details/remarksonruralsc00smit)
- Josef Müller-Brockmann, *Grid Systems in Graphic Design* (Niggli, 1981).

## From lecture to lab

[Open the Week 5 lab and chapter exercises](../../../labs/04-interaction-design.md).

## Separate class materials

[Existing lab slides](../../../spring-2027/part-b/week-04-visual-hierarchy-layout-and-interaction-cues-neu.html) · [Lab handout](../../../spring-2027/handouts/04.html)
