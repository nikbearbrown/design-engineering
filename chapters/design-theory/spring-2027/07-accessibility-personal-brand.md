# Week 07 · Accessibility Is Your Personal Brand

[Design lecture chapters](README.md) · [Previous](06-color-typography-and-logos.md) · [Next](08-the-same-10-images.md)

**Lecture source:** Nina Harris, *Accessibility Is Your Personal Brand*. Chapter adaptation; worked examples are teaching examples unless noted.

## What your work shows before you explain it

Open a portfolio, a résumé, and a tool demo the way another person might encounter them. On the portfolio, project descriptions are pale gray on white. In the tool, the main action works with a mouse, but pressing Tab never reaches it. The résumé looks good at first glance, but it is a picture of text. Each choice communicates something about how the work was designed and checked. Someone can stop before reaching the best part of the portfolio, and you may never hear why.

Accessibility is part of your personal brand because the work itself is the evidence. The point is to make an artifact usable, not to add a badge or claim that it is inclusive. Design for people with disabilities, and recognize that constraints also change with context: a broken wrist, a noisy room, glare on a phone, or a screen that is zoomed up.

## The four questions in WCAG

The [Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/) give us a shared set of success criteria for web content. Use level AA as the course target. The levels are cumulative: AA includes the applicable A and AA criteria. Passing a few selected tests is a useful result, not a claim of full conformance.

| Principle | Question | Example of a design response |
| --- | --- | --- |
| Perceivable | Can a person get the information? | Give meaningful images text alternatives, caption speech, and keep text distinct from the background. |
| Operable | Can a person get through the task? | A keyboard user can reach each control, see where focus is, and get out of a dialog. |
| Understandable | Do the instructions and result make sense? | Give inputs visible labels, name actions plainly, and say how to recover from an error. |
| Robust | Does the content work with assistive technologies? | Use semantic headings and native controls so a screen reader can identify their name, role, and state. |

## Color, type, and layout

[WCAG’s minimum text contrast](https://www.w3.org/TR/WCAG22/#contrast-minimum) is 4.5:1 for ordinary text and 3:1 for large text, with specified exceptions. Large text is typically at least 24 CSS pixels at regular weight or about 18.7 CSS pixels when bold. Essential visual information in active controls and graphics has a separate [3:1 non-text contrast criterion](https://www.w3.org/TR/WCAG22/#non-text-contrast), with its own applicability and exceptions. Measure the actual foreground against the actual background. The deck’s gray-on-white example is a near miss: `#787878` on white is about 4.42:1. It fails for ordinary text; do not round it up. A branded color still needs to work in its assigned role.

Increase type size when it helps, but judge the reading experience as well as the starting number. Try [200% text resizing](https://www.w3.org/TR/WCAG22/#resize-text) and check [reflow at the equivalent of 320 CSS pixels wide](https://www.w3.org/TR/WCAG22/#reflow), allowing for content that genuinely requires two dimensions. If labels clip, a panel covers the action, or the reader has to scroll sideways through ordinary prose, repair the layout. Give errors a clear message and, where helpful, an icon. [Color cannot be the only cue](https://www.w3.org/TR/WCAG22/#use-of-color).

## Check the résumé, the tool, and the site

1. **Résumé:** Select and copy a paragraph. If it is only an image, replace it with real text. Selectable text is a first check, not proof of accessibility. Inspect heading tags and reading order, listen to how the PDF reads with assistive technology, and give links descriptive text.
2. **Tool:** Put the mouse aside. Use Tab, Shift+Tab, Enter, and Space to complete the main task. Check visible focus, labeled inputs, and whether the error identifies the problem and gives a next step. Use a screen reader to check that the result or status is available without sight.
3. **Portfolio:** Open one case study. Check real headings, text alternatives for informative images, video captions, and legibility over photos. Zoom and confirm that the navigation and evidence links still work. Start with an automated scan if useful, then test the actual task yourself; a scan cannot tell you whether a person can understand an error or finish a journey.

For print, projected slides, or video, carry over the same design judgment: type that can be read at the expected distance, a quiet background, redundant cues, and captions or spoken explanations as appropriate. Web conformance is not a blanket claim about those media.

## Practice: record a failure and a repair

Pick a real portfolio page, résumé, or tool. Give a peer one goal without explaining the interface. Watch for the first point where they cannot perceive a cue, operate a control, or understand what happened. Record **artifact and version, task, check, observed result, and repair**. Repeat the same task after the change. “Keyboard tested” tells a reviewer less than “Tab skipped the submit control; after switching to a native button, Tab reaches it and Enter submits.” Carry one documented finding and its retest into the Week 8 critique.

## Separate class materials

[Existing lab slides](../../../spring-2027/part-b/week-10-accessible-design-and-human-usability-checks-neu.html) · [Lab handout](../../../spring-2027/handouts/10.html)
