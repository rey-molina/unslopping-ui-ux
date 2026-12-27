# Unslopping UI-UX

A skill for Claude Code and other AI agents that cleans up web interfaces that look AI-generated: too many badges, glows and slogans, uneven gaps, mismatched corners. It keeps your brand, removes the noise, then fixes what's missing: empty states, forms, keyboard access and more.

## See the difference

![The example dashboard before and after: the camera closes in on each section and labels what was wrong and what changed](assets/demo.webp)

[Watch it as a video](assets/demo.mp4) (40 seconds, can be paused).

<details>
<summary>Compare the still screenshots</summary>

The same dashboard, before and after rules 1-24.

**Before:** gradients, emoji, a badge on every card, a slogan and a "Submit" button.

![Dashboard before: gradients, emoji, badges on every card and uneven spacing](examples/before.png)

**After:** one title, even cards, one accent color, a button that says what it does.

![Dashboard after: one title, even cards, one accent color](examples/after.png)

On a phone, the old version scrolls sideways by 215px. The new one stacks.

<p>
  <img src="examples/before-phone.png" alt="Before on a phone: cards run off the side of the screen" width="49%" align="top">
  <img src="examples/after-phone.png" alt="After on a phone: cards in two columns, then stacked" width="31%" align="top">
</p>

</details>

## How much it improves

<img src="assets/chart-before-after.svg" alt="Before to after: slop findings 15 to 0, text sizes 9 to 3, layout problems 5 to 0, card gaps 3 to 1, corner sizes 3 to 1" width="420">

These numbers come from the bundled scripts run on the two example pages. They show what the skill measures, not a promise for your app.

## What it can do

<img src="assets/chart-rules.svg" alt="66 rules: delete 16, refine 13, align 11, data 7, forms 6, states 5, access 5, theme and speed 3" width="420">

| Area (rules) | What you get |
|--------------|--------------|
| **Delete the noise** (1-10, 47-49, 63-65) | A screen that says less: no glows, eyebrow labels, sparkles icons or cards inside cards |
| **Align to one grid** (11-18, 53-55) | Even spacing and corners: one gutter, one inner padding, one left edge |
| **Show data honestly** (19-24, 66) | Numbers you can trust: no half-month comparisons, one axis per chart, one date format |
| **Refine the interaction** (25-34, 56-58) | Motion that explains: menus grow from their button, errors point at the field |
| **States** (35-38, 59) | No dead ends: empty, loading and error screens say what to do next |
| **Forms** (39-42, 60-61) | Less retyping: visible labels, right keyboard, nothing lost on a failed submit |
| **Access** (43-46, 62) | Works for more people: keyboard, zoom, color that isn't the only signal |
| **Theme, formats, speed** (50-52) | Holds up in real use: dark mode, local dates and money, light lists |

## How it works

```mermaid
flowchart TD
    A[Look, scan and measure] --> B[Delete the noise]
    B --> C[Align and fix the data]
    C --> D[States, forms, access, motion]
    D --> E{Measures clean<br>and flows work?}
    E -- no --> B
    E -- yes --> F[Report what changed]
```

## Install

One command, for Claude Code and other agents. It needs [Node.js](https://nodejs.org):

```bash
npx skills@1.12.2 add rey-molina/unslopping-ui-ux -g
```

It asks which agents to install for. Leave out `-g` to add the skill to the current project only. To choose up front, add `-a claude-code`, `-a codex`, `-a cursor`, `-a gemini-cli` or `-a opencode`.

Without Node.js, clone it into your agent's skills folder:

```bash
# Claude Code
git clone https://github.com/rey-molina/unslopping-ui-ux.git ~/.claude/skills/unslopping-ui-ux

# Codex, Cursor, Gemini CLI, OpenCode and others that read ~/.agents/skills
git clone https://github.com/rey-molina/unslopping-ui-ux.git ~/.agents/skills/unslopping-ui-ux
```

Then ask your agent something like "unslop this dashboard". In Claude Code you can also type `/unslopping-ui-ux`.

## Security check

> [!TIP]
> **Risk score: 7/100, "safe"** (lower is better)
>
> Scanned with [SkillSpector](https://github.com/NVIDIA/skillspector), NVIDIA's open-source scanner for agent skills, on 27 December 2026 (v2.13.9, static scan).

It raised one medium finding: the skill does not declare which tools it uses. `scan.py` reads the files in the folder you give it and writes nothing. Neither script goes online or runs other commands.

**We recommend running your own scan before you install this or any other skill.** This result is our own scan, not an approval by NVIDIA, and the score can change with new versions. With [SkillSpector installed](https://github.com/NVIDIA/skillspector#installation), run:

```bash
skillspector scan https://github.com/rey-molina/unslopping-ui-ux --no-llm
```

## What is inside

| File | What it does |
|------|--------------|
| `SKILL.md` | The workflow and all 66 rules |
| `scripts/scan.py` | Lists decoration in your code and counts radii, gaps and text sizes. Python 3, nothing to install |
| `scripts/measure-layout.js` | Paste it in the browser console to measure gaps, corners and alignment on the page |
| `examples/before.html`, `after.html` | The same dashboard, before and after |
| `examples/refine.html` | A working page with the interaction rules 25-30 |

The tools also work without Claude:

```bash
python3 scripts/scan.py path/to/your/app
```

Add `--strict` to make it exit with an error when it finds something, for example in CI. Findings are hints, not verdicts.

## Credits

The first rules are paraphrased from these videos and adjusted while fixing a real app:

- [How to unslop your UI, part 1](https://x.com/gkurttech/status/2136014514784989589) and [part 2](https://x.com/gkurttech/status/2136422260567314558) by @gkurttech
- [Dashboard spacing and design](https://x.com/amananimates/status/2136448897799327762) by @amananimates
- [25 UI details](https://x.com/guanmo_ai/status/2136382942633209987), shared by @guanmo_ai, made by Luckforest

Rules 53-62, and additions to 36, 51 and 52, are adapted from [17 more UI details](https://x.com/the_luckforest/status/2136854435271692576) by Luckforest.

Rules 63-66, and additions to 9, 13, 18, 23 and 47, are adapted from [How to unslop your UI, part 3](https://x.com/gkurttech/status/2137095387035128179) by @gkurttech.

Rules 35-52 draw on:

- [Web Interface Guidelines](https://github.com/vercel-labs/web-interface-guidelines) by Vercel
- [What's new in WCAG 2.2](https://w3.org/WAI/standards-guidelines/wcag/new-in-22/) by W3C
- [Vibe-coded UI checklist](https://standoutmcp.io/guides/fix-vibe-coded-ui-checklist) by StandoutMCP

## License

[MIT](LICENSE)
