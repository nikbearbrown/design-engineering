# Week 07 · Accessibility Is Your Personal Brand

[Design lecture chapters](README.md) · [Previous](06-color-typography-and-logos.md) · [Next](08-the-same-10-images.md)

**Lecture source:** Nina Harris, *Accessibility Is Your Personal Brand*. Chapter adaptation; worked examples are teaching examples unless noted.

## What your work shows before you explain it

Open a portfolio, a résumé and a tool demo the way another person might encounter them. On the portfolio, the project descriptions are pale gray on white. In the tool, the main action works with a mouse, but pressing Tab never reaches it. The résumé looks good at first glance, but it's a picture of text. Each of those choices tells the reader something about how the work was designed and checked. Someone can stop before reaching the best part of the portfolio — and you may never hear why.

That last sentence is the one to hold on to, because it explains a puzzle.

Every February, the nonprofit WebAIM runs an automated accessibility scan of the home pages of the top million websites. In its 2026 report, 95.9 percent of those home pages had detected failures against WCAG 2, the international accessibility guidelines, averaging 56.1 detected errors per page. The most common failure, found on 83.9 percent of home pages, was low-contrast text: exactly the pale gray on white in the portfolio above. And WebAIM is careful to say that its scan catches only what software can catch. A page with no detected errors isn't thereby accessible.

So here's the puzzle. Low contrast is among the easiest failures to fix — often a single color value. The most-visited sites in the world have designers, budgets and design systems. Why does the easiest failure keep being the most common?

Because it fails silently. A person who can't read the pale gray doesn't file a bug report. They close the tab. The keyboard user who can't reach the Submit button doesn't email you; they apply somewhere else. A failure nobody reports is a failure nobody fixes, and it goes on quietly turning people away.

That's why Nina frames accessibility as part of your personal brand. **The work itself is the evidence.** Before you explain anything, the artifact has already told the reader whether you thought about them. The point is to make the artifact usable, not to add a badge or claim that it's inclusive.

Who are we designing for? Start with disabled people, because they're the people the barriers exclude most completely. The World Health Organization estimates that 1.3 billion people — about one in six people worldwide — experience significant disability. Then recognize, as the lecture does, that constraints also change with context: a broken wrist, a noisy room, glare on a phone, a screen that's zoomed up. Microsoft's inclusive design toolkit calls this the persona spectrum. A design that works for someone with one arm also works for someone with an arm in a cast and for a new parent holding a baby. The spectrum widens who benefits. It doesn't change who the design is for first.

### What you'll be able to do

By the end of this chapter, you can:

- **Map** a barrier in your own work to one of WCAG's four principles — perceivable, operable, understandable, robust — and to the success criterion that names it.
- **Calculate** a contrast ratio from hex values, **decide** whether it passes for the role the color plays, and **choose** a shade that does.
- **Test** text resizing and reflow, and **repair** a layout that forces sideways scrolling.
- **Check** a résumé, a tool and a portfolio by hand — keyboard, structure, labels, errors — and **explain** what an automated scan can and can't tell you.
- **Record** a failure and a repair precisely enough that a reviewer could repeat both, and **state** the result without overclaiming.

### What you need coming in

Week 05's visual hierarchy and Week 06's color and type choices: this chapter checks whether those choices work for the people who will actually use them. Week 01's evidence record, because a documented accessibility repair is one of the strongest entries you can put in it. No prior accessibility knowledge is assumed. One worked example reads a few lines of HTML and CSS.

Next week is the midterm critique. You'll carry one documented accessibility finding, and its retest, into it.

## Four questions, one standard

### WCAG's four principles

The [Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/), published by the W3C in October 2023, give designers and developers a shared set of testable success criteria for web content. Use **level AA** as this course's target. The levels are cumulative: AA includes all the applicable level A criteria plus the AA ones.

The criteria are organized under four principles. Each is really a question about a person trying to do something:

| Principle | Question | Example of a design response |
| --- | --- | --- |
| Perceivable | Can a person get the information? | Give meaningful images text alternatives, caption speech, and keep text distinct from the background. |
| Operable | Can a person get through the task? | A keyboard user can reach each control, see where focus is, and get out of a dialog. |
| Understandable | Do the instructions and result make sense? | Give inputs visible labels, name actions plainly, and say how to recover from an error. |
| Robust | Does the content work with assistive technologies? | Use semantic headings and native controls so a screen reader can identify their name, role and state. |

Notice the order. It follows a person through an encounter: first they have to *get* the information, then *act* on it, then *understand* what happened, and all of it has to survive being delivered through whatever technology they use. A failure early in the chain makes everything after it irrelevant. A beautifully written error message doesn't help someone whose keyboard never reaches the form.

### Why criteria, not a checklist of techniques

Here's the design decision behind WCAG that's worth understanding. The success criteria say *what* must be true — text has at least a certain contrast, every function is available from a keyboard — without saying *how* to build it. The how lives in separate, non-normative techniques documents that can change as technology changes. That's why a criterion written years ago still applies to a framework released last month.

What does that design optimize for? Testability across technologies. A reviewer can check a criterion against a page without knowing how it was built. What does it give up? Some needs are hard to express as a pass/fail test, especially many cognitive and learning needs, and the W3C has published supplementary guidance for exactly that reason. Passing the criteria is the floor of good design, not the ceiling.

That leads to an honest-claims rule the lecture states directly: **passing a few selected tests is a useful result, not a claim of full conformance.** "I checked contrast and keyboard access on the submission flow" is a true and useful sentence. "My site is WCAG compliant" claims you checked every applicable criterion on every page. Week 09 returns to this kind of claim in detail.

### Worked example: mapping three silent failures

**The problem.** Map each failure from the opening to the principle it breaks and the success criterion that names it.

**What's given (teaching example).** The pale gray portfolio text; the tool whose main action can't be reached with Tab; the résumé that's a picture of text.

**Step 1 — The pale gray text.** The reader can't reliably *get* the information, so this is **perceivable**. The criterion is 1.4.3 Contrast (Minimum): 4.5:1 for ordinary text. The next section measures it.

**Step 2 — The unreachable action.** The person can see the button but can't *get through the task*, so this is **operable**. The criterion is 2.1.1 Keyboard: all functionality available from a keyboard. Look one layer down, though. The usual cause is a clickable `<div>` pretending to be a button. A screen reader can't tell it's a button, so this also fails **robust**, under 4.1.2 Name, Role, Value. One design shortcut, two principles broken.

**Step 3 — The picture of text.** A screen reader finds an image with nothing to read, and a person who zooms gets blurry pixels instead of larger text. That's **perceivable**: 1.1.1 Non-text Content, and 1.4.5 Images of Text, which asks for real text wherever the presentation can be achieved with text.

**Sanity check.** Each mapping should predict who gets stuck. Contrast fails a reader with low vision, or anyone reading in glare. The keyboard failure blocks anyone who doesn't use a mouse, including many screen-reader users and people with motor disabilities. The image résumé fails screen-reader users completely, and it also fails software that tries to read the text. Three different groups, three different principles — and the person who made the portfolio would hear from none of them. ✓

**The general lesson.** Naming the principle tells you *who* is stuck. Naming the criterion tells you *what to test*. You need both: the first keeps the person in view, and the second keeps the check repeatable.

*[Figure 1: Three artifacts, three silent failures](figures/07-accessibility-personal-brand.md#f01). Who gets stuck at each one, and would you ever hear about it?*

### Where students go wrong

Students treat WCAG as a checklist to tick at the end. The principles are design questions, and they're cheapest to answer while the design is still being made.

Students turn a scan into a claim. "Lighthouse gave it 100" means the automated checks passed. It doesn't mean a person can complete the task.

And students design for "users" and add "users with disabilities" later. That ordering is how the Submit button ends up as a `<div>`.

## Color, type and layout

### Measure the actual pair

WCAG's minimum text contrast is **4.5:1** for ordinary text and **3:1** for large text, with specified exceptions such as logos and purely decorative text. Large text means at least 24 CSS pixels at regular weight, or about 18.7 CSS pixels when bold. A separate criterion, 1.4.11 Non-text Contrast, asks for **3:1** for the visual information needed to identify active controls and their states — the edge of an input field, a focus outline, the icon that *is* the button — and for the parts of graphics needed to understand them.

The contrast ratio compares the relative luminance of two colors, how bright each looks to the eye on a scale from 0 (black) to 1 (white):

$$\text{contrast} = \frac{L_{\text{lighter}} + 0.05}{L_{\text{darker}} + 0.05}$$

To get $L$ from a hex color, divide each red, green and blue value by 255; convert each to a linear value (if $c \le 0.04045$, use $c/12.92$; otherwise $((c + 0.055)/1.055)^{2.4}$); then weight them: $L = 0.2126R + 0.7152G + 0.0722B$. Measure the *actual* foreground against the *actual* background — the gray text on the card it sits on, not on the page behind the card.

### Worked example: the near miss

**The problem.** The deck's portfolio uses `#787878` gray text on white. Does it pass? If not, what's the smallest change that does?

**Step 1 — Luminance of `#787878`.** All three channels are 120. $120/255 = 0.4706$, which is above 0.04045, so the linear value is $((0.4706 + 0.055)/1.055)^{2.4} = 0.1878$. With equal channels the weights sum to 1, so $L = 0.1878$.

**Step 2 — Contrast against white** ($L = 1$):

$$\frac{1.05}{0.1878 + 0.05} = \frac{1.05}{0.2378} = 4.415$$

That's about 4.42:1. It fails for ordinary text.

**Step 3 — Don't round it up.** It's tempting to call 4.42 "basically 4.5." WCAG's own guidance says the thresholds aren't rounded: 4.499:1 fails. The threshold is a line, and this color is on the wrong side of it.

**Step 4 — Find the passing neighbor.** Darken one step at a time and recompute:

| Text color | Contrast on white | Ordinary text (4.5:1) |
| --- | --- | --- |
| `#787878` | 4.42:1 | Fails |
| `#777777` | 4.48:1 | Fails |
| `#767676` | 4.54:1 | Passes |

So `#767676` is the lightest neutral gray that passes on white. The change is two steps of one channel value — invisible to most viewers, decisive for the readers who need it.

**Sanity check.** The three ratios should move in the right direction: darker text, higher contrast. They do. And the margin is thin: `#767676` clears the line by 0.04. Put that gray on an off-white card instead of pure white, and it may fail again, which is why you measure the actual pair. ✓

**The general lesson.** Contrast is a number with a threshold. Measure the real pair, don't round, and when it fails, darken until it passes.

### A brand color in its assigned role

The lecture adds a line that matters for anyone building an identity: a branded color still needs to work in its assigned role. One color can pass in one role and fail in another, because the roles have different thresholds.

**Worked example (hypothetical brand).** A student's brand teal is `#14B8A6`. Compute its contrast against white, and test it in three roles: body text, large headings and control borders.

| Shade | Contrast on white | Body text (4.5:1) | Large text (3:1) | Control borders, non-text (3:1) |
| --- | --- | --- | --- | --- |
| `#14B8A6` brand teal | 2.49:1 | Fails | Fails | Fails |
| `#0D9488` darker | 3.74:1 | Fails | Passes | Passes |
| `#0F766E` darkest | 5.47:1 | Passes | Passes | Passes |

The brand teal fails every role as a color *on white*. It can still be the brand color — as a large fill area behind dark text, for example, after checking that pair. The darker shade works for large headings and borders. The darkest shade works for links and body text. A design system that assigns shades to roles keeps the brand recognizable without making the brand the reason someone can't read your page. (These hex values come from a common open-source palette; the brand is invented for the example.)

*[Figure 2: The same hue in three roles](figures/07-accessibility-personal-brand.md#f02). Which shade can carry which job?*

### Resize, reflow and color alone

Increase type size when it helps, but judge the reading experience as well as the starting number. Two criteria test what happens when a reader makes things bigger.

**Resize text** (1.4.4) asks that text can be resized up to 200 percent without losing content or function. Try it. If labels clip or a panel covers the action, repair the layout.

**Reflow** (1.4.10) asks that content can be presented at a width equivalent to **320 CSS pixels** without scrolling in two dimensions, except for content that genuinely needs a two-dimensional layout, such as a map or a data table. Where does 320 come from? WCAG's explanation: 320 CSS pixels is what a 1,280-pixel-wide browser window becomes at 400 percent zoom — $1280 / 4 = 320$. The criterion protects people with low vision who zoom in a long way on an ordinary laptop. Having to scroll sideways to read every line of ordinary prose is the failure.

**Worked example: a panel that won't reflow.** A portfolio case study has a fixed 480-pixel-wide sidebar of project facts next to the main text. At 400 percent zoom on a 1,280-pixel window, the viewport is 320 CSS pixels wide — narrower than the sidebar alone. The reader now has to scroll sideways to read each line. The repair is to let the layout collapse to one column when the space runs out:

```css
/* Before: the sidebar is always 480px wide, so a 320px viewport overflows */
.case { display: flex; }
.facts { flex: 0 0 480px; }

/* After: the two columns wrap into one when there isn't room */
.case { display: flex; flex-wrap: wrap; gap: 1.5rem; }
.facts { flex: 1 1 18rem; max-width: 100%; }
.story { flex: 3 1 20rem; }
```

**Sanity check.** Set your browser window to 1,280 pixels wide, zoom to 400 percent, and read the page. If ordinary text never requires horizontal scrolling, it passes. Responsive design tools can approximate this, but the zoom test is the one WCAG describes. ✓

Finally, **color cannot be the only cue** (1.4.1). An error shown only by turning a field's border red fails anyone who doesn't perceive that red. Give the error a clear message in text, and, where helpful, an icon. Redundant cues aren't extra decoration; each one is a second route to the same meaning.

*[Figure 3: Reflow at 320 CSS pixels](figures/07-accessibility-personal-brand.md#f03). Where does the reader have to scroll sideways, and what fixed it?*

### Where students go wrong

Students check contrast on the page background, not on the card or image the text actually sits on.

Students choose a brand color first and check it last. Check the role when you assign it.

And students test at their own zoom level only. Your default view is one data point. The person with low vision is reading at 200 or 400 percent.

## Check the résumé, the tool and the site

### What automated checks can and can't tell you

Automated scanners are useful. They're fast, they catch measurable failures like missing alternative text and low contrast, and they never get bored. But their limits are measurable too. In 2017, the UK Government Digital Service built a deliberately broken web page containing 142 accessibility barriers and ran it through popular automated tools. The best single tool caught well under half of them, and about 29 percent of the barriers weren't flagged by any of the ten tools tested. GDS's advice was to combine automated testing with manual checking, a full audit and testing with users.

The reason is structural, not a matter of tools improving. A scanner can tell whether an image *has* alternative text; it can't tell whether the text *means* anything. It can tell whether a form field has a label; it can't tell whether a person understands the error message after a failed submission or can finish the journey. Start with an automated scan if it's useful. Then test the actual task yourself.

### Three hand checks

**The résumé.** Select and copy a paragraph. If you can't, it's an image; replace it with real text. Selectable text is a first check, not proof of accessibility. In a PDF, inspect the heading tags and reading order — tagged PDFs carry the structure a screen reader needs, and there's an ISO standard for accessible PDF, PDF/UA. Listen to how the PDF reads with assistive technology. Give links descriptive text: "Request-checker case study" tells a listener where the link goes, while a raw URL read aloud character by character doesn't.

**The tool.** Put the mouse aside. Use Tab, Shift+Tab, Enter and Space to complete the main task. Check that you can always see where focus is (2.4.7 Focus Visible), and that the focused control isn't hidden behind a sticky header or banner (2.4.11 Focus Not Obscured, new in WCAG 2.2). Check that inputs have labels, and that an error identifies the problem and gives a next step. Then use a screen reader to check that the result or status is available without sight.

**The portfolio.** Open one case study. Check for real headings, text alternatives for informative images, captions on video, and text that stays legible over photos. Zoom and confirm that navigation and evidence links still work.

For print, projected slides or video, carry over the same design judgment: type that can be read at the expected distance, a quiet background, redundant cues, and captions or spoken explanations as appropriate. Web conformance is not a blanket claim about those media.

### Worked example: the button that Tab skips

**The problem.** In the tool demo, the main action works with a mouse but can't be reached with Tab. Find the cause, fix it, and record the result.

**What's given (teaching example).** The Submit control is built like this:

```html
<div class="btn-primary" onclick="submitForm()">Submit</div>
```

**Step 1 — Diagnose.** A `<div>` isn't focusable and has no role. Tab skips it because browsers only put focusable elements in the tab order. A screen reader announces "Submit" as plain text, if it announces it at all, not as a button. Enter and Space do nothing because nothing listens for them. One element fails 2.1.1 Keyboard and 4.1.2 Name, Role, Value at once.

**Step 2 — Choose the fix.** You could add `tabindex="0"`, `role="button"`, and key handlers for Enter and Space — that's three repairs to recreate what the browser already provides. The W3C's guidance on ARIA states the principle as its first rule: if a native HTML element already has the semantics and behavior you need, use it instead of repurposing another element and adding ARIA. So:

```html
<button type="submit" class="btn-primary">Submit</button>
```

A native `<button>` is focusable, announces itself as a button, and responds to both Enter and Space. Keep the visual style in the class. And don't remove the focus outline with `outline: none` unless you replace it with a visible focus style of your own.

**Step 3 — Retest the same task.** Tab from the top of the form: focus reaches the inputs, then Submit, with a visible outline. Enter submits. Space submits. A screen reader announces "Submit, button."

**Step 4 — Record it.** The lecture is pointed about this: "Keyboard tested" tells a reviewer less than "Tab skipped the submit control; after switching to a native button, Tab reaches it and Enter submits." The second sentence names the failure, the change and the retest. A reviewer could repeat it.

**Sanity check.** Did the fix change anything for mouse users? No: same style, same click behavior. Did it fix more than the reported problem? Yes. Space now works, and screen readers now identify the control, neither of which the original report mentioned. Native elements tend to repair failures you hadn't found yet. ✓

**The general lesson.** Prefer the native element. It carries behavior you'd otherwise have to rebuild, test and maintain.

*[Figure 4: The tab path, before and after](figures/07-accessibility-personal-brand.md#f04). Where did focus go, and what changed?*

### Where students go wrong

Students test with a mouse because that's how they built it. The keyboard test takes two minutes and finds the failures that block people completely.

Students write alternative text that describes pixels instead of purpose. "Screenshot" isn't an alternative; "Before-and-after request list: incomplete requests now labeled with the missing document" is.

And students remove focus outlines because they look untidy. The outline is how a keyboard user knows where they are. Restyle it; don't delete it.

## Putting it together: record a failure and a repair

The lecture's practice turns everything in this chapter into one repeatable habit. Pick a real portfolio page, résumé or tool. Give a peer one goal without explaining the interface. Watch for the first point where they can't perceive a cue, operate a control, or understand what happened. Record five things, then repeat the same task after the change:

| Field | What goes in it |
| --- | --- |
| Artifact and version | Which file, page or build, and when |
| Task | The one goal you gave the peer |
| Check | What you tested: keyboard path, contrast pair, zoom and reflow, screen reader |
| Observed result | What actually happened, in plain terms |
| Repair and retest | What you changed, and what happened on the same task afterward |

**Worked record (teaching example).**

| Field | Entry |
| --- | --- |
| Artifact and version | Portfolio, case study page, build of [date] |
| Task | "Find the evidence that the request checker was tested." |
| Check | Contrast of case-study body text; peer reading at 200% zoom |
| Observed result | Body text `#787878` on white measured 4.42:1. The peer slowed down and skipped the evaluation paragraph, the one holding the evidence. |
| Repair and retest | Text changed to `#767676` (4.54:1). Same task, same zoom, a new peer: they found the evaluation paragraph and read out the result. |

Look at what that record does. It's specific enough to repeat. It claims only what was checked. And it's evidence, in the Week 01 sense, of exactly the judgment a reviewer wants to see: you noticed a barrier, changed the design and verified the change. That is the sense in which accessibility is your personal brand. Not a badge on the footer, but a record of care that someone else can check.

Say it accurately, too. "Checked text contrast and the keyboard path on the case-study page and the submission form on [date]; fixed one contrast failure and one unreachable control" is a strong portfolio sentence. "Fully accessible" is a claim almost no one can support, and a reviewer who knows the field will notice.

Carry one documented finding and its retest into the Week 08 critique.

## What would change my mind

**The curb-cut framing.** `[contested]` Accessibility writing often leans on the curb-cut effect, a term popularized by Angela Glover Blackwell's 2017 *Stanford Social Innovation Review* essay. Curb cuts were fought for by disability activists — Berkeley installed its first official one in 1972 — and they turned out to help people with strollers, luggage and carts too. This chapter uses the same move with the persona spectrum. The legal scholar Blake Reid titled a 2022 paper "The Curb-Cut Effect and the Perils of Accessibility without Disability." The risk, as I read it, is that once the argument rests on benefits to everyone, disabled people can drop out of the reason the work gets done. That's why this chapter puts disabled people first and the situational examples second. If I saw evidence that situational framing makes teams *more* attentive to disabled users' needs in practice, I'd lean on it harder. I haven't seen that evidence either way.

**"Reviewers notice."** `[HYPOTHESIS]` The chapter's title implies that accessibility failures shape how reviewers see your work. I don't have a study showing that hiring reviewers notice contrast or keyboard failures in portfolios. The stronger claim doesn't depend on reviewers at all: the people who hit the barrier are excluded, silently, whether anyone with hiring power notices or not.

**How much the scanners miss.** `[verify]` The GDS audit dates from 2017, and automated tools have improved since. The direction of the finding — scanners catch measurable properties, not whether a person can finish a task — is structural. The exact share they miss today is worth rechecking before you quote a number.

## Chapter summary

You can now look at any artifact you've made — portfolio, résumé, tool — and ask the four WCAG questions in order: can a person get the information, get through the task, understand what happened, and do it with the technology they use? You can map a barrier to a principle and a success criterion, which tells you who is stuck and what to test. You can compute a contrast ratio, refuse to round a near miss, and choose a shade that passes for the role it plays. You can test resizing and reflow and repair a layout that forces sideways scrolling. You can check the keyboard path by hand, prefer native elements over imitations, and know what an automated scan can't see. And you can record a failure and a repair precisely enough that a reviewer could repeat both.

**The one idea that matters most:** the work itself is the evidence. An artifact tells its reader whether you thought about them before you say a word.

**The mistake to watch for:** treating a passed scan, or a few passed checks, as a claim of full accessibility. Report what you checked and what you fixed — nothing more.

**The Feynman test:** you should be able to show a classmate, with a calculator and their own portfolio, why `#787878` fails on white and `#767676` passes, and then watch them try to reach their own Submit button without a mouse.

## Connections forward

Week 08 is the midterm critique. It asks whether your work is recognizably yours, and it insists that a stronger visual idea doesn't excuse a barrier to reading or action. Bring one documented finding from this week — the check, the first result, the repair and the retest — and expect the critique to retest it against whatever you've changed since. Week 09 picks up the honesty half of this chapter: a claim about your work, including a claim about its accessibility, should be no bigger than the evidence behind it.

## From lecture to lab

The [Week 7 lab and chapter exercises](../../../labs/10-evaluation-usability.md#5-week-7-design-chapter-exercises) pair automated checks with human evaluation. The [human decision lab in Week 10](../../../labs/07-agentic-systems.md) shows a related pattern: a script checks that the quoted wording appears, and a named person decides whether it supports the interpretation. Accessibility testing needs the same distinction. A tool can check a measurable property, but a person still needs to judge whether the result works in use. [The Week 6 lab](../../../labs/05-design-systems.md) also covers cues that do not rely on color alone.

## Sources

- Nina Harris, *Accessibility Is Your Personal Brand*. Course lecture deck.
- W3C (2023), [Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/), including [1.4.3 Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html), [1.4.10 Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow), [1.4.11 Non-text Contrast](https://www.w3.org/TR/WCAG22/#non-text-contrast), [1.4.4 Resize Text](https://www.w3.org/TR/WCAG22/#resize-text) and [1.4.1 Use of Color](https://www.w3.org/TR/WCAG22/#use-of-color).
- WebAIM (2026), [The WebAIM Million: The 2026 report on the accessibility of the top 1,000,000 home pages](https://webaim.org/projects/million/).
- World Health Organization (2023), [Disability fact sheet](https://www.who.int/news-room/fact-sheets/detail/disability-and-health), and *Global report on health equity for persons with disabilities* (2022).
- Microsoft, [Inclusive 101](https://inclusive.microsoft.design/articles/inclusive-101-guidebook) and the Inclusive Design Toolkit, on the persona spectrum.
- Government Digital Service (2017), [“What we found when we tested tools on the world’s least-accessible webpage”](https://accessibility.blog.gov.uk/2017/02/24/what-we-found-when-we-tested-tools-on-the-worlds-least-accessible-webpage/) and the [accessibility tool audit](https://alphagov.github.io/accessibility-tool-audit/).
- W3C, [Using ARIA](https://www.w3.org/TR/using-aria/), “First Rule of ARIA Use.”
- Angela Glover Blackwell (2017), [“The Curb-Cut Effect,”](https://ssir.org/articles/entry/the_curb_cut_effect) *Stanford Social Innovation Review*, Winter 2017.
- W3C (2021), [Making Content Usable for People with Cognitive and Learning Disabilities](https://www.w3.org/TR/coga-usable/), Working Group Note.
- Blake E. Reid (2022), “The Curb-Cut Effect and the Perils of Accessibility without Disability,” working paper, SSRN.
