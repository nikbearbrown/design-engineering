# Week 06 · Color, typography, and logos
*Loud is not the same as recognizable, and different is not the same as legible.*

[Design lecture chapters](README.md) · [Previous](05-visual-hierarchy-and-composition.md) · [Next](07-accessibility-personal-brand.md)

**Lecture source:** Nina Harris, *Introduction to Branding & AI: Color, Typography and Logos; Mastering 12 Design Principles*. Chapter adaptation; worked examples are teaching examples unless noted.

## The two most different colors you can't read

Open any color wheel and find red and green. They sit directly across from each other. In the wheel's own logic, they're complements, as different as two colors can be. Now set a paragraph of pure red text (`#FF0000`) on a medium green background (`#008000`) and try to read it. Most people find the edges seem to shimmer and the letters are hard to hold onto. You can read it, slowly, the way you can read a sign through a rain-streaked windshield.

That's a puzzle. If these two colors are as different as colors get, why can't you read one on the other?

Because the wheel is arranged by one property and reading depends on another. The wheel arranges **hue**: whether a color is reddish, greenish, bluish. Reading depends mostly on **lightness**: how much light each color sends to your eye. Your visual system finds letter edges by detecting a change in light, and it's far less sensitive to a change in hue alone. Red and green differ enormously in hue. In lightness, these two are nearly twins.

You can put a number on "nearly twins," and by the end of the next section you'll be able to compute it yourself. On the standard scale used for screen accessibility, this red has a relative luminance of about 0.21 and this green about 0.15, out of a range from 0 (black) to 1 (white). The resulting contrast ratio is about 1.3 to 1. The usual minimum for body text is 4.5 to 1. And for the roughly 1 in 12 men and 1 in 200 women with a color vision deficiency, most often affecting red and green, the hue difference that was doing all the work can largely disappear too.

Hold on to the general lesson, because the rest of the chapter is built on it. A single color has more than one job, and each job listens to a different property. Hue can carry identity and relationships. Lightness carries legibility. A choice that makes something look *different* on one property can leave it nearly identical on the property the reader actually needs. The same thing happens across a whole identity: making an element loud doesn't make it good at its job.

*[Figure 1 brief](figures/06-color-typography-and-logos.md#f01).*
## One identity, three different jobs

Color organizes attention and creates relationships. Type carries language and signals emphasis. A logo identifies the source of a thing. Making all three loud is a common way to hide the identity in its own decoration. Start with the qualities the audience should recognize, then show what each element does for the reader.

That paragraph is the whole chapter in compressed form, so let's unpack why "loud everywhere" backfires. Attention is relative. An element stands out only by differing from what surrounds it. Make the logo large, the headings colorful, and the type expressive all at once, and nothing differs from anything: every element is shouting, so the reader hears noise. Worse, the identity becomes the decoration itself. Take away the banner and the color wash, and nothing distinctive is left, because nothing was ever doing a job. It was all just volume.

The alternative is to treat the three elements as specialists. Color's job is to organize: to tell the reader what goes with what and where to act. Type's job is to carry language at the right level of emphasis, so the reader knows what to read first and what to read only if they need it. The logo's job is to answer one question, *who made this?*, at every size the thing will ever appear. Each specialist does its job best when it isn't also trying to do the others' jobs.

And the starting point isn't a swatch or a font specimen. It's the set of qualities the audience should recognize. In Week 03 you learned to name a brand's character and test that reading against evidence. This week turns character into decisions. If the studio you're designing for should feel patient and plain-spoken, that's a constraint on every color, type, and logo choice that follows. The test for each choice is the same: what does this do for the reader?

## Color: give every color a role and a constraint

The first move is to stop thinking about colors and start thinking about **roles**. Define surface, text, accent, and state colors. Each role is a job, and each job comes with a constraint you can check.

The **surface** role is the background a reader's content sits on. The **text** role carries words, and its constraint is legibility against the surface. The **accent** role marks the one thing you most want found, typically the primary action, and its constraint is frequency: it works only if it's rare. The **state** role signals conditions such as error, success, or warning, and its constraint is redundancy: it must never depend on color alone.

To check the text constraint, you need the machinery behind that 1.3 to 1 number.

### The machinery: luminance and contrast

Screen colors are written as three channels, red, green, and blue, each from 0 to 255. Relative luminance turns those three numbers into one number for how bright the color looks, in three steps. The formula below follows the definition the Web Content Accessibility Guidelines (WCAG) use.

*Step 1: scale each channel to the range 0 to 1.* Divide by 255. Call the result $c$.

*Step 2: undo the screen's brightness curve.* Screens don't send light in proportion to the stored number; the stored values are compressed so more of them go to dark tones, where your eye is more sensitive. To get back to physical light, apply:

$$c_{\text{lin}} = \begin{cases} \dfrac{c}{12.92} & \text{if } c \le 0.04045 \\[2ex] \left(\dfrac{c + 0.055}{1.055}\right)^{2.4} & \text{otherwise} \end{cases}$$

(The WCAG 2 text prints the threshold as 0.03928 rather than 0.04045. No 8-bit channel value falls between the two numbers, so for ordinary hex colors the difference never matters.)

*Step 3: weight the channels by how sensitive your eye is to each.*

$$L = 0.2126\,R_{\text{lin}} + 0.7152\,G_{\text{lin}} + 0.0722\,B_{\text{lin}}$$

Look at those weights before moving on. Green counts more than three times as much as red and nearly ten times as much as blue. That's why pure green looks bright and pure blue looks dark, even though each is a single channel at full strength. It's also the hook's answer in miniature: pure red gets only red's small weight, and a half-strength green gets green's large weight times a smaller number, and the two products land close together.

The **contrast ratio** between two colors compares their luminances:

$$\text{contrast} = \frac{L_{\text{lighter}} + 0.05}{L_{\text{darker}} + 0.05}$$

The $0.05$ added to each term stands in for stray light reflecting off a real screen, and it keeps the ratio finite when one color is pure black. The ratio runs from 1 to 1 (identical colors) up to 21 to 1 (black on white).

WCAG 2's minimum for ordinary text is 4.5 to 1. Large text (at least 18 point, or 14 point bold) needs 3 to 1, and so do the visual boundaries of interface components like buttons and form fields.

### Worked example: checking a studio palette

*The problem.* A studio's draft palette uses a warm orange accent, `#E8590C`, on a white surface, with dark slate body text, `#1F2937`. (These values are mine, chosen for teaching.) Can the accent be used for text links in body copy?

*What's given.* Two colors; the 4.5 to 1 body-text threshold.

*The reasoning.* Convert the accent's channels. Red is 232, green 89, blue 12.

Step 1 gives $c = 0.9098,\ 0.3490,\ 0.0471$.

Step 2 gives linear values of about $0.807,\ 0.0999,\ 0.0037$. (All three are above the threshold, so each uses the power branch.)

Step 3:

$$L = 0.2126(0.807) + 0.7152(0.0999) + 0.0722(0.0037) \approx 0.1716 + 0.0715 + 0.0003 = 0.2433$$

White has $L = 1$. So:

$$\text{contrast} = \frac{1 + 0.05}{0.2433 + 0.05} = \frac{1.05}{0.2933} \approx 3.58$$

*The answer.* At 3.58 to 1, the accent fails for body-size link text. It passes for large text, for icons, and for the outline of a button. And white text *on* an accent-colored button gets the same 3.58 (the ratio doesn't care which color is in front), so button labels must be large or bold enough to count as large text.

*Check against intuition.* Orange on white is a famously "bright but hard to read" pairing, and 3.58 sits between the large-text and body-text lines. That matches. For comparison, the slate body text on white comes out at about 14.7 to 1, comfortably legible.

Now push the example one step further, because this is where the system thinking pays off. Suppose you darken the accent to `#C2410C` so it can serve as link text. On white it reaches about 5.2 to 1, which passes. But the studio also has a dark-mode surface, `#111827`. On that dark surface, the darker accent drops to about 3.4 to 1 and fails, while the *original* orange reaches about 5.0 and passes.

| Accent value | On white `#FFFFFF` | On dark `#111827` |
|---|---|---|
| `#E8590C` (original) | 3.58 : 1 | 4.95 : 1 |
| `#C2410C` (darkened) | 5.18 : 1 | 3.43 : 1 |

*The general lesson.* No single orange works as link text on both surfaces. The accent is a *role*, and a role can need a different value on each surface. A palette written as a list of hex codes can't express that. A palette written as roles ("accent on light surface," "accent on dark surface") can.

<!-- → [TABLE: full role-by-surface palette for the studio — rows: surface, text, note text, accent, error; columns: light-surface value, dark-surface value, contrast against its surface, what the role is allowed to do (e.g., "accent: primary action, current-page indicator only"). Student should see each role carry its constraint alongside its color.] -->

### What the color wheel is for

None of this makes the color wheel useless. A color wheel can help generate alternatives. Complementary pairs, analogous runs, and triads are quick ways to propose candidates that relate to each other in hue. But notice what the wheel shows you and what it hides. It shows hue relationships. It is silent about lightness, which is the property legibility depends on. So use the wheel to propose and the contrast math, plus real contexts, to decide. Every pair a harmony scheme suggests still has to pass the same checks as any other pair.

### Why a restrained accent is easy to find

A restrained accent can make the primary action easy to find, and there's a mechanism behind that. In Anne Treisman and Garry Gelade's 1980 work on visual attention, people searched displays for a target that differed from everything else by a single feature, such as color. Those targets seemed to pop out: finding them took about the same time whether the display held a few items or many. When the target could only be identified by a *combination* of features, search slowed as the display grew.

Translate that to a page. If the accent appears in exactly one place, it's a single-feature target, and the eye finds it almost for free. If every heading, every link, and every icon is also accent-colored, the primary action no longer differs from its neighbors by color. The reader has to fall back on slower searching: reading labels, comparing positions. Spending the accent everywhere doesn't make the page more on-brand. It makes the one thing you wanted found harder to find.

### What colors mean depends on who's looking

Color associations vary across situations and cultures, so test the actual pairs and contexts. The research here is more interesting than either "red means danger everywhere" or "color meaning is purely cultural." Domicele Jonauskaite and colleagues (2020) surveyed 4,598 people across 30 nations who matched 12 color terms to 20 emotion concepts. They found strong shared patterns across nations, and they also found that a person's nation predicted associations beyond those shared patterns, with closer agreement between nations that were linguistically or geographically near each other.

Notice what that study measured: associations to color *words*. Your audience will meet a particular orange, at a particular size, next to particular words, on a particular screen. That's another reason to test the actual pairs and contexts, not the category.

### State colors carry backup

Never use the brand accent as the only way to signal an error. There are two separate reasons, and either one would be enough.

The first is access. WCAG's "Use of Color" criterion asks that color never be the only visual means of conveying information. An error shown only by turning a field red disappears for anyone who can't distinguish that red from its surroundings. So an error needs a second carrier: an icon, a text message that names the problem, a change in position or border weight.

The second is role collision. Suppose the accent is orange and the error color is a red, `#C92A2A`. Their contrast with each other is only about 1.5 to 1. They differ almost entirely in hue, which is exactly the channel that fails for many readers. And if a brand's accent *is* red, the collision is total: every primary button looks a little like an error, and every error looks a little like the brand. Roles exist so that a color never has to mean two things at once.

## Typography: give text a role, then test it at the size it lives at

Typography gets the same treatment. Give titles, body text, labels, and notes distinct roles. A **title** orients: it tells the reader where they are. **Body** text carries the content and has to be comfortable over many lines. A **label** names a control or a field, often at small sizes, and has to be readable at a glance. A **note** is secondary: captions, timestamps, fine print. The note role is where designers most often get into trouble, because "secondary" tempts a lighter gray. The studio's note gray, `#6B7280`, scores about 4.8 to 1 on white, just over the line. One step lighter, `#9CA3AF`, drops to about 2.5 and fails. "Quiet" has a floor.

### The category is a signal, not a reading test

Serif, sans serif, display, and script fonts can send different signals, but the label on the category is not a reading test. That second half of the sentence has real research behind it. John T. E. Richardson's book-length review of the legibility research found that the most common result, across studies of printed material, is no difference between serif and sans serif typefaces, and that studies of on-screen reading have been inconclusive. He also found some evidence that the two categories differ in their connotations. In one tightly controlled experiment, Aries Arditi and Jianna Cho (2005) generated typefaces that differed only in serif size and found a small legibility advantage for serifs, which they attributed to the extra letter spacing the serifs required, not to the serifs themselves.

So the category earns its place as a signal. It can say "established" or "contemporary" or "handmade" to a reader. What it can't do is tell you whether a particular font will be readable in your particular label at your particular size. That depends on features you can only see at that size: how tall the lowercase letters are relative to the capitals (the x-height), how open the gaps in letters like *c*, *e*, and *a* are, how much space sits between letters, and whether shapes like *I*, *l*, and *1* stay distinct. Display and script faces are usually drawn for large sizes, and those details are the first to collapse when the type gets small.

That's why you compare families at the sizes they will actually appear. A specimen sheet at 72 point tells you how a font behaves at 72 point. Your labels might be 12 pixels tall.

*[Figure 2 brief](figures/06-color-typography-and-logos.md#f02).*
### Variable fonts: a continuum you have to quantize

Variable fonts offer adjustable axes such as weight or width; use those options to build a controlled hierarchy rather than arbitrary styles.

Some background helps. Variable fonts arrived as part of version 1.8 of the OpenType font specification, announced jointly by Adobe, Apple, Google, and Microsoft in September 2016. Instead of shipping separate files for Regular, Semibold, and Bold, a variable font stores a design space and lets you pick any point along its axes. The registered axes include weight (`wght`), width (`wdth`), slant (`slnt`), italic (`ital`), and optical size (`opsz`). Optical size is worth knowing about, because it's the type designer's answer to the previous section: a font with an `opsz` axis changes its own proportions to suit the size it's set at.

Here's the design tension. A weight axis that runs from 100 to 900 gives you hundreds of usable values. That's power, and it's also the trap. If every heading gets whatever weight looked right in the moment, you end up with 560 here and 610 there, and no reader can tell which level is which. The hierarchy becomes arbitrary. The axis is a continuum; the system's job is to pick a few points on it and name them.

One standard way to pick points for size is a **modular scale**: start from a base size and multiply by a fixed ratio for each step up.

$$s_n = b \times r^{\,n}$$

Here $b$ is the base size (usually the body text), $r$ is the ratio, and $n$ is the step number.

*Worked example.* With a 16-pixel base and a ratio of 1.25:

$$s_0 = 16,\quad s_1 = 20,\quad s_2 = 25,\quad s_3 = 31.25,\quad s_4 \approx 39.06$$

Round them to 16, 20, 25, 31, and 39 pixels and assign roles: body at 16, a subheading at 20 or 25, a title at 31 or 39. Then do the same for weight, with a few named stops: say 400 for body, 600 for labels, 700 for titles. Notes might sit *below* the base, at 13 pixels (one step down: $16 / 1.25 = 12.8$).

*Check.* Do adjacent steps look different at actual size? A 1.25 ratio makes each level a quarter larger than the last, which is usually visible. A ratio of 1.05 would give steps too close to tell apart, and you'd be back to arbitrary styles with extra math. The general lesson: a constraint isn't a limit on design. It's what makes the hierarchy readable, because readers can only learn levels that stay put.

## Logos: identify the source at every size

The logo has the narrowest job of the three, and the most unforgiving tests. Try the wordmark and symbol at page-header and thumbnail size, in one color and on light and dark backgrounds.

Each test targets a different way a logo fails. At **page-header** size, a few dozen pixels tall, a long name may already be squeezing into illegibility. At **thumbnail** size, such as the 16-by-16-pixel icon in a browser tab, thin strokes vanish, small enclosed spaces fill in, and taglines turn to gray fuzz. The **one-color** test checks whether the logo still works when it can't use color at all: stamped, embossed, printed on a single-ink job, overlaid on a photo. **Light and dark backgrounds** check whether it holds up when the surface flips, the same lesson the accent color taught you.

If details disappear or the name becomes unreadable, simplify the small version. This is the idea behind sets of responsive lockups: a full lockup (symbol plus full name) for generous space, a short lockup (symbol plus a shortened name) for tight space, and the symbol alone for the smallest sizes. Each version is drawn for its size, not shrunk from the big one, much as an optical-size axis redraws letters for small text instead of shrinking the large design.

Then the final instruction: specify the version to use, rather than asking a teammate to improvise. Here's why that matters more than it sounds. Every time someone has to guess which logo version fits, how much clear space to leave, or whether the reversed version is allowed on that photo, they make a small design decision without the information the original designer had. Those decisions drift. One teammate stretches the full lockup to fit, another recolors it to match a slide theme, and six months later the identity is a family of cousins. A specification designs those decisions in advance: which version at which minimum width, which color variant on which surface, how much space around it.

In a course on branding and AI, there's an extra reason. The teammate who improvises is increasingly an AI tool asked to "make a one-page summary in our brand." It will pick a logo version, a color, and a type size for you, confidently, unless the specification tells it what the rules are. A written spec is the contract that lets a person *or* a model reproduce the identity without guessing.

<!-- → [INFOGRAPHIC: a logo usage spec sheet for a fictional studio — three lockups (full, short, symbol) each shown at its minimum width with a dashed clear-space box; color variants (full color, one-color dark, one-color reversed) shown on light, dark, and photo backgrounds; a "never" row (stretched, recolored, tagline at thumbnail size). Student should see a spec as a set of decisions made before anyone needs them.] -->

## Worked example: two surfaces for a studio

Here's this week's worked example, carried through step by step. The studio is fictional.

*The problem.* A studio needs a portfolio header and a downloadable one-page project summary. The two surfaces have different sizes, different viewing conditions (a screen and, often, a printer), and different constraints. How do you make them read as one identity?

*What's given.* The color roles and type roles developed above, a full lockup and a short lockup, and two candidate visual treatments to compare.

*Step 1: give both surfaces the same roles.* Give both the same type and color roles. Not the same pixels; the same *roles*. The title role on the web header might be 39 pixels at weight 700; on the printed summary, the same role might be 20 points at weight 700. The accent on a white page and the accent on the dark header can be different values of the same role, as you saw earlier. What carries across is the system: which role does which job, at which step of the scale.

*Step 2: choose the lockup by testing, not by preference.* Use a shorter lockup for the summary if the full name does not fit legibly. "Fit" here means the actual test: print the summary at actual size, or view it at the size people will see it, and check whether the full name in the header reads without effort. If it doesn't, the short lockup is the correct choice, not a compromise. Then run the one-color test too, since a downloaded summary is likely to meet a grayscale printer.

*Step 3: compare two versions with readers.* Compare a version with colored headings everywhere against one with a single accent and neutral body text. Show each version to readers who haven't seen your design process, and ask two questions. Ask which heading readers noticed first and whether they could still tell the source without the large banner.

Each question tests a different job. The first tests color's job of organizing attention. If readers of the colored-headings version name some section heading first instead of the project title or the primary action, the accent has been spent on the wrong thing; it's no longer a single-feature target. The second question tests whether the identity lives in the system or only in the decoration. If readers can name the source only when the large banner is present, the type roles, color roles, and short lockup aren't carrying the identity on their own, and the summary page, which has no room for a banner, won't carry it either.

*Step 4: fix the rule, not the file.* Change the system rule that caused a problem, not just the one file in front of you. Suppose the colored-headings version is the one that misdirected attention. The tempting fix is to recolor the headings on this summary and move on. The durable fix is to find the rule that produced them, something like "headings use the accent color," and rewrite it: "The accent marks the primary action and the current location only. Headings get their hierarchy from size and weight." Now the fix applies to the header, the summary, and the slide deck no one has made yet.

*Check.* Does the new rule survive the other surface? Apply it to the dark header: the accent appears once, at the value chosen for dark surfaces, and the headings step down the type scale in the text color. If the rule works on both surfaces without exceptions, it's a system rule. If it needs an exception on its first use, it isn't finished.

*The general lesson.* An identity is consistent when its rules are consistent, not when its files happen to match. When something goes wrong, trace it back to the rule that caused it.

## What would change my mind

I've argued for restraint throughout this chapter, and I should say where that argument is weakest.

The claim that a single accent beats colored headings rests on the pop-out mechanism: one rare color is easy to find. But some documents aren't about finding one thing. In a long reference document where readers jump between sections, color-coded headings might help navigation more than they hurt it. Here's the evidence that would change my mind: readers of the restrained version taking reliably longer to locate a named section in a long document than readers of a color-coded version. I'd expect restraint to win on short surfaces like headers and summaries and to lose ground as documents get longer and more navigational. `[HYPOTHESIS]`

The contrast formula also deserves honesty. WCAG 2's contrast ratio is the current standard, and it's referenced in accessibility requirements in many places, which is why this chapter teaches it. It also has serious critics. The developers of an alternative, the Accessible Perceptual Contrast Algorithm (APCA), argue that the WCAG 2 math misjudges contrast among dark colors, which matters more as dark mode spreads. The contrast method for the next version, WCAG 3, had not been settled as of April 2026. `[contested]` The W3C's own explanatory material notes that text can pass the ratio nominally and still have much lower contrast in practice, for example with very thin type. So treat 4.5 to 1 as a floor you must clear, not as proof that something is readable.

Next week takes up accessibility and personal brand directly. The two rules from this chapter that you'll keep using there are the contrast floor and the rule that color never travels alone.

## From lecture to lab

[Open the Week 6 lab and chapter exercises](../../../labs/05-design-systems.md).

## Separate class materials

[Existing lab slides](../../../spring-2027/part-b/week-05-color-typography-and-a-reusable-identity-neu.html) · [Lab handout](../../../spring-2027/handouts/05.html)
