# Chapter 7 figure briefs

[Back to Chapter 7](../07-accessibility-personal-brand.md). Five editable approaches per figure are for instructor comparison. This is not final art. Ask a reader each row’s question without explaining the visual. Every figure in this chapter must itself meet the chapter’s checks: text contrast of at least 4.5:1, no meaning carried by color alone, and a text alternative that states the figure’s point.

## F01

**Three artifacts, three silent failures.** Who gets stuck at each one, and would you ever hear about it?

**Brief:** Three thumbnails in a row: a portfolio case study with pale gray body text, a tool form with a Submit control and a keyboard-focus path that jumps from the last input to the page footer, and a résumé whose text cannot be selected. Beneath each, two labeled lines: the WCAG principle it breaks (perceivable; operable and robust; perceivable) with the success criterion number, and the person who gets stuck (a reader with low vision or in glare; a keyboard or screen-reader user; a screen-reader user or a reader who zooms). A final row under all three reads "reported to you: no." Caption: Each failure blocks a different person, and none of them sends a bug report. Naming the principle tells you who is stuck; naming the criterion tells you what to test.

**Alternatives:** Three-column failure strip · Principle-to-person matrix · Journey line with three drop-off points · Before/after pairs · Silent-exit diagram.

**Evidence note:** Fictional artifacts based on the lecture's opening examples. The contrast value for the portfolio text is computed in the chapter.

## F02

**The same hue in three roles.** Which shade can carry which job?

**Brief:** Two panels. Left: three neutral gray swatches on white — `#787878`, `#777777`, `#767676` — each with its computed contrast (4.42:1, 4.48:1, 4.54:1) and a pass or fail label in words for ordinary text, with a vertical line marking 4.5:1. Right: three teal swatches — `#14B8A6`, `#0D9488`, `#0F766E` — with their contrast on white (2.49:1, 3.74:1, 5.47:1) and a small grid showing pass or fail for body text, large text and control borders. Use labels and symbols, not color alone, for pass and fail. Caption: A near miss is still a miss, and a brand hue can pass in one role and fail in another. Assign shades to roles, then measure the actual pair.

**Alternatives:** Swatch ladder with threshold line · Role-by-shade grid · Number line of ratios · Text samples set in each color · Brand token table.

**Evidence note:** Ratios computed with the WCAG relative-luminance formula. The teal brand is fictional; hex values come from a common open-source palette.

## F03

**Reflow at 320 CSS pixels.** Where does the reader have to scroll sideways, and what fixed it?

**Brief:** Two narrow viewport frames, each labeled "1,280 px window at 400% zoom = 320 CSS px." Left (before): a case-study page with a fixed 480-pixel facts sidebar beside the story; the sidebar runs off the right edge, and a horizontal scrollbar and a sideways arrow mark the overflow. Right (after): the same content stacked in one column, facts above story, with only vertical scrolling. A small inset shows the two CSS rules that changed. Caption: The content didn't change; the layout learned to collapse. Ordinary prose should never require sideways scrolling at this width.

**Alternatives:** Before/after viewports · Zoom sequence at 100%, 200% and 400% · Overflow measurement diagram · Breakpoint timeline · Annotated CSS-to-layout mapping.

**Evidence note:** Fictional portfolio layout. The 320/1,280/400% relationship comes from WCAG's explanation of the Reflow criterion.

## F04

**The tab path, before and after.** Where did focus go, and what changed?

**Brief:** Two copies of the same form, each with numbered circles showing the order in which Tab moves focus. Before: focus moves 1 (name), 2 (email), 3 (file), then jumps to 4 (footer link), skipping the Submit control, which is labeled "div, no role, not focusable." After: focus moves 1, 2, 3, then 4 lands on Submit, shown with a visible focus outline and the label "button: focusable; announced as 'Submit, button'; Enter and Space submit." Beneath, the one-line record: "Tab skipped the submit control; after switching to a native button, Tab reaches it and Enter submits." Caption: One element change fixed the tab order, the screen-reader announcement and the Space key, two of which nobody had reported yet.

**Alternatives:** Numbered tab-order overlay · Accessibility-tree comparison · Keyboard-only storyboard · Code-to-behavior table · Record card with before and after.

**Evidence note:** Fictional form. The record sentence is quoted from the lecture source.
