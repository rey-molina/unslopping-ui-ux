---
name: unslopping-ui-ux
description: Use when a web UI looks AI-generated, vibecoded, generic or cluttered, when a dashboard has uneven spacing, mismatched corners or misaligned cards, or when asked to unslop, clean up, polish, declutter or review the UI/UX of a page, dashboard, admin panel or web app.
---

# Unslopping UI-UX

## Overview

An interface looks like slop for two reasons: it **says too much** (labels, badges, glows, slogans) and it **measures nothing** (every gap and corner is slightly different). Delete first, then put what is left on one grid.

Keep the product's own brand, colors, fonts and framework. This is a cleanup, not a redesign.

## Workflow

1. **See it.** Open the real screens at 1440px and 390px with realistic data: long names, many rows, negative numbers, a failed item, an empty account. Thin demo data hides most problems.
2. **Scan the code:** `python3 scripts/scan.py <folder>` lists decoration and counts how many radii, gaps and text sizes are in use.
3. **Measure each screen:** run `scripts/measure-layout.js` in the browser console (or through a browser tool). It reports gaps, corners, left edges and cards that end at different heights. Trust the numbers over your eye.
4. **Delete** (rules 1-10, 47-49 and 63-65), then **align** (11-18, 53-55), **fix the data display** (19-24, 66), **cover states, forms and access** (35-46, 50-52, 59-62), and only then **refine the interaction** (25-34, 56-58).
5. **Critique your own result and delete once more.**
6. **Verify:** measure again, click through the main flows with mouse and keyboard, check the phone size (and dark mode, if there is one), run the project's tests.

Report what changed per screen, and list separately anything you noticed but did not change.

## Delete

| # | Rule | Do this |
|---|------|---------|
| 1 | No decoration as design | Remove glows, color gradients and blurred blobs. Flat surfaces. A soft neutral shadow sets cards apart, not a border; things that float get a deeper one. In dark mode, where shadows fade, use a lighter card surface. Keep a transparent 1px border so forced-colors mode still draws the edge |
| 2 | No colored left borders | Show state with text or a small icon |
| 3 | No eyebrow labels | The heading is enough: no small caps line above it |
| 4 | No text that repeats | If the subtitle restates the title, delete it. One title per page |
| 5 | Badges are for exceptions | "Failed" gets a badge; "Active" on every row is plain text |
| 6 | Emoji are not icons | One icon set, one size, one stroke. No ✓ ★ → typed as characters |
| 7 | No fake life | No pulsing "live" dot unless something is live |
| 8 | No invented numbers | Every figure comes from data. No made-up trends or "trusted by" counts |
| 9 | Plain words | Say what it does, not "powered by AI" or "seamless". If the sentence works without "elevate" or "cutting-edge", delete the word |
| 10 | Never a modal over a modal | Success is a short toast. Dialogs are for decisions |

## Align

| # | Rule | Do this |
|---|------|---------|
| 11 | One gutter | The same gap between cards, horizontally and vertically (16px works) |
| 12 | One inner padding | Every card uses the same inset, and so does the page margin (24px works) |
| 13 | One left edge | Top bar, page title and first card start at the same x, on every page, and the content keeps one width. In a form, title, labels, fields and button share that edge |
| 14 | Rows end together | Cards side by side share top and bottom. Let the chart fill the spare height |
| 15 | A short radius scale | At most five: tag, control, inner box, card, pill. All cards match |
| 16 | One sidebar inset | Logo, icons, section labels and avatar share one line; so do all the labels |
| 17 | A short type scale | About six sizes. Sentence case. Bold only for the thing you look for first |
| 18 | One accent color | It marks the main action and the current page. Neutrals do the rest: no color per row, category or icon unless it tells you something |
| 53 | Center by eye | An icon that measures centered can look off (a play triangle, an arrow). Nudge the icon, never the box |
| 54 | Headings break evenly | `text-wrap: balance` on headings, so no word is left alone |
| 55 | Space shows what belongs together | Inside a card, a label sits closer to its own field than to the next group |

Put these in design tokens (`--gutter`, `--card-pad`, `--radius-*`, `--shadow-*`) so the next page gets them for free.

## Show data

| # | Rule | Do this |
|---|------|---------|
| 19 | KPI card order | Label, number, one line of context. Same inset in each card |
| 20 | Compare only what compares | A half-finished month against a full one is a false drop. Compare rates, or say "8 this month" |
| 21 | One axis per chart | Two scales make heights meaningless. Plot series that share a unit; show exact values on hover |
| 22 | Numbers line up | Right-aligned, tabular figures, never broken over two lines. Drop decimals only where cents don't matter |
| 23 | The whole row is clickable | One real link per row, stretched over it, so keyboard and screen readers still work. The row gets a quiet background on hover |
| 24 | Buttons name the action | "Save reminder", not "OK" or "Submit" |
| 66 | One format per kind | Dates in a list are all written the same way, and so are amounts: not "Jan 4", "01/05/27" and "Friday" together, nor "$1.4k" beside "$980.00" |

## Refine

Motion is allowed when it answers a question: where did this come from, where did it go, did it work? Otherwise leave it out.

| # | Rule | Do this |
|---|------|---------|
| 25 | Nested corners are concentric | Inner radius = outer radius - the padding between them. Applies when the padding is smaller than the outer radius |
| 26 | Menus grow from their button | Set `transform-origin` to the corner that touches the trigger. Start at about 97% size, not at zero |
| 27 | Selection slides | The background of the active tab glides from the previous one |
| 28 | Lists close gently | Fade the removed row, then close the gap. Update counters at once |
| 29 | Confirm where the result lands | If an item moves to another tab or cart, pulse that counter once |
| 30 | Errors point at the problem | Message beside the field, plus one short shake. Never the shake alone |
| 31 | Show first, sync after | Only for harmless, reversible actions, and roll back if saving fails. Never for money or records others rely on |
| 32 | Protect what can't be undone | Offer undo when possible. If not, ask first or use hold-to-delete with a keyboard equivalent |
| 33 | Toasts stack | Several messages become one pile that opens on hover and focus, not a wall |
| 34 | Hover is forgiving | A submenu survives a diagonal move toward it. Tooltips wait once, then the neighbors show at once |
| 56 | A press is felt | Buttons shrink slightly while pressed (`:active`, about 97%) |
| 57 | Direction has meaning | If steps or pages slide, forward goes left and back goes right (mirrored for right-to-left) |
| 58 | Dragged items snap | Near a valid spot, the item settles into it, and the spot is visible before release |

Limits: 150-300ms, once, never blocking input. Prefer `transform` and `opacity`. Ease out: start fast, end slow. Turn it off under `prefers-reduced-motion`.

Skip by default: text that decodes letter by letter, rolling digits, staggered entrances, theme wipes, stretchy scrolling, 3D carousels. They suit a launch page, not a screen someone uses every day.

`examples/refine.html` is a working page with rules 25-30 in plain CSS and JavaScript.

## States

| # | Rule | Do this |
|---|------|---------|
| 35 | No blank dead ends | Empty, no-results and error states say why and offer the next step |
| 36 | Loading keeps the shape | Skeletons match the final layout. A busy button keeps its width and label and adds a spinner, or reads "Saving" then "Saved" in place |
| 37 | The URL holds the view | Filters, tab and page number survive reload and sharing. Active filters are visible and removable |
| 38 | Long text is expected | Wrap or truncate without breaking the layout, and keep the full value reachable |
| 59 | A cut list looks cut | Fade the edge only while there is more to scroll. It is a hint, not decoration (rule 1) |

## Forms

| # | Rule | Do this |
|---|------|---------|
| 39 | Visible labels | Every field has one. A placeholder is not a label |
| 40 | Let the device help | Correct `type`, `inputmode` and `autocomplete`. Never block paste. 16px inputs on phones |
| 41 | A failed submit loses nothing | Keep what was typed and focus the first error |
| 42 | Respect the typing | Never ask for the same thing twice. Warn before losing unsaved changes |
| 60 | Errors wait their turn | Check a field when the person leaves it, not while typing. Clear the message as soon as it is fixed |
| 61 | Accept any format | Take spaces and dashes in phone and card numbers, then clean them up |

## Access

| # | Rule | Do this |
|---|------|---------|
| 43 | Color is never the only signal | Pair it with a word, icon or shape |
| 44 | Keyboard does everything | Esc closes, focus returns to where it was, sticky bars never hide it |
| 45 | Dragging is optional | Anything draggable also works by click or tap |
| 46 | Don't fight the browser | Never disable zoom. Headings go in order. Each page has its own title |
| 62 | Edge controls reach the edge | A control pinned to a screen edge or corner is clickable right up to it, with no dead strip |

## More to delete

| # | Rule | Do this |
|---|------|---------|
| 47 | No card inside a card | Separate with space or one divider. No outline around each row or value either |
| 48 | No icon tiles | Drop the tinted box with an icon on every card or heading |
| 49 | No template layout | No rows of identical feature cards. Long text is left-aligned, not centered |
| 63 | No drawn photos | A place, product or person needs a real photo, not a gradient scene or an SVG drawing. If there is none, use a plain placeholder and say so |
| 64 | No sparkles icon | An AI feature is named by what it does: "Summarize", "Shorten". No stars or magic wand beside it |
| 65 | One primary button | One filled button per view, for the main action. The others are quiet |

## Theme, formats and speed

| # | Rule | Do this |
|---|------|---------|
| 50 | Dark mode is checked | If there is one, check every screen in both and set `color-scheme` |
| 51 | Format for the reader | Dates, numbers and money follow the user's locale. Long card and account numbers show in groups (usually four) |
| 52 | Keep it light | Images have set dimensions and lazy-load below the fold. Page or virtualize long lists. A tiny blurred placeholder can hold a large image until it arrives |

## Always

- **Nothing jumps.** Reserve the height of charts, images and messages before they load.
- **One skeleton.** Pages of one app share header, width and card structure. Reuse a component before writing one.
- **Quiet scrollbars.** `scrollbar-width: thin`, matching the surface.
- **Phones are a layout, not a squeeze.** KPIs in 2 x 2, rows stacked, no sideways scroll on the page.
- **Keep it accessible.** Text contrast 4.5:1, visible focus, labels on icon buttons, 44px touch targets.

## Example

```html
<!-- Before: eyebrow, emoji, slogan, badge for the normal case, vague button -->
<div class="card" style="border-left:4px solid #7c3aed; border-radius:22px">
  <small class="eyebrow">OVERVIEW</small>
  <h3>🚀 Your Invoices</h3>
  <p>Seamlessly manage all your invoices in one place.</p>
  <span class="badge">ACTIVE</span>
  <button>Submit</button>
</div>

<!-- After -->
<section class="card">
  <h2>Invoices</h2>
  <p>3 overdue</p>
  <button>Send reminders</button>
</section>
```

`examples/before.html` and `examples/after.html` show the same dashboard before and after rules 1-24.

## Common mistakes

- **Restyling instead of deleting.** A prettier badge is still a badge nobody needs.
- **Fixing one page.** If the gap is wrong on one screen, fix the token, not the screen.
- **Judging spacing by eye.** 16 and 24 look alike in a screenshot. Measure.
- **Removing meaning with the decoration.** Color that carried a state needs a word in its place.
- **Trusting utility classes blindly.** Purged CSS builds drop unused classes, so a new one may do nothing. Check it on screen.
- **Polishing before deleting.** Motion on a cluttered screen is more clutter. Rules 25-34 and 56-58 come last.
- **Overriding the brand.** If the project's style guide conflicts with a rule, say so and ask.
