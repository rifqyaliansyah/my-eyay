# my-eyay

Claude Code plugins for building web apps.

| Plugin | Skill | What it does | How to use |
|---|---|---|---|
| `web-ui` | `text-density` | Asks for a text level (minimal / medium / rich) and, on marketing pages, a copywriting style before writing UI; removes label-repeating helper text and AI clichés | Runs on its own when you build or change UI · `/web-ui:text-density` |
| `web-ui` | `image-to-html` | Rebuilds a page from design images as responsive HTML + Tailwind (CDN) + vanilla JS using measured values; anything it can't reproduce faithfully becomes a replaceable placeholder; optional careful mode | Attach an image and ask to build it · `/web-ui:image-to-html` |
| `web-ui` | `motion` | Adds animation to any page or app (HTML, React, Next.js, Vue): plain CSS by default, Motion or GSAP only when an effect needs it and you agree | Say "tambahin animasi" · `/web-ui:motion` |
| `workflow` | `feature-steps` | Builds a feature in tested stages across sessions, tracked in a temporary `_tasks/<feature>/` folder | `/workflow:feature-steps <feature>` to start; later just say "kerjakan tahap 2 login" |

Every skill answers in the language you use when you call it.

## Install

```bash
claude plugin marketplace add rifqyaliansyah/my-eyay
claude plugin install web-ui@my-eyay
claude plugin install workflow@my-eyay
```

Install either plugin alone if you only want that one. To try one without installing, clone the repo and run `claude --plugin-dir ./plugins/<plugin-name>`.

## web-ui

### text-density
- **Minimal**: labels and titles only. Placeholders show formats, errors stay short.
- **Medium**: adds helper text only where something could confuse.
- **Rich**: explanations in most places, never repeating what's visible.
- **Styles** (marketing pages only): Professional & formal, Casual & friendly, Persuasive / sales, Short & punchy.
- At every level: buttons say what happens, errors say how to fix them, no clichés, varied landing-page sections, no invented facts.

It doesn't run when you're rebuilding a design from an image. The text there comes from the design.

### image-to-html

Output: `index.html` (Tailwind Play CDN) + `script.js` + `assets/`.

- **Measured, not guessed.** `scripts/measure.py` reads the image directly (Pillow + numpy, no browser) for exact colors, design width, section bands, text line positions, column widths and gaps, plus zoomed crops of small details. Values that aren't on Tailwind's scale are used as they are (`text-[46px]`), not rounded.
- Text from the design is copied exactly.
- Icons use Lucide. Simple decorations and simple logo marks are built in CSS or SVG.
- **Placeholders you replace by dropping in a file.** Photos, illustrations and complex decorations become `<img src="assets/…">`. Until the file exists, a labelled box shows, such as "Ilustrasi 576×464". Add the file and the real image appears. Nothing is imitated.
- Content the image doesn't show (collapsed FAQ answers, other tabs) gets a visible marker instead of invented text.
- Always responsive. If you only send a desktop image, it designs the mobile version itself. It also reads several images at once: desktop + mobile + interaction states, or several pages with a shared header and footer.
- Interactive parts work: mobile menu, tabs, accordions, sliders, toggles, modals.
- Before reporting, it checks a list of typical AI tells: line-height, button heights, thin borders, shadows, text shades, alignment and mobile overflow.
- The report lists its guesses (with 2 alternative fonts when unsure), the asset files to add, and missing content.

**Careful mode (mode teliti)**: say "mode teliti" or "pixel perfect banget". It renders the page, puts it side by side with the design, flags the areas that differ, and fixes them over 1–2 rounds. It needs Playwright the first time (`pip install playwright && python -m playwright install chromium`) and takes a few minutes longer.

**For the best results, send:**
- a sharp screenshot or Figma export, not a phone photo, and tell it the design width (for example 1440px)
- a separate image for mobile and for each interaction state (open menu, hover, modal) if they must match exactly
- the real assets (logo, photos, illustrations) as files
- font names and color codes, if you know them

The Tailwind Play CDN is meant for development. Switch to a Tailwind build before going live.

### motion

Works on any page or app: plain HTML, React, Next.js or Vue. Say "tambahin animasi", "kasih efek pas di-scroll" or similar.

1. **Level** (asked if you don't say):
   - **Halus**: fade-up on scroll, hover feedback.
   - **Sedang**: adds a hero entrance and a word-by-word heading, plus smoother accordions and menus.
   - **Heboh**: adds one or two signature effects, such as parallax, a sticky section that steps through content, a progress bar or count-up.
2. **Plan**: what moves in each section. Claude waits for your OK unless you said "langsung aja".
3. **Engine**: **plain CSS by default**, with no library. If an effect really needs a library, the plan asks first and names the size and a CSS alternative:
   - **Motion** (a few kB): springs, and enter/exit animations in React or Vue.
   - **GSAP** (~27 kB): long scroll timelines and pinning.

   If the project already has an animation library (Framer Motion, GSAP), it uses that one and never adds a second.

Rules at every level:
- only a few deliberate movements
- only transform and opacity on scroll
- content stays visible if animation can't run
- no movement for people with "reduce motion" turned on
- one speed setting to change

## workflow: feature-steps

```
_tasks/                  # temporary, added to .gitignore
└── login/
    ├── login.md         # plan: research, decisions, steps (approved before coding)
    ├── step1_done.md    # written after you confirm step 1 passed your testing
    └── step2_done.md
```

1. `/workflow:feature-steps login`: Claude reads the project, then asks which standard features to include, whether to research first and whether to compare competitors. It writes `login.md` and waits for your approval.
2. "kerjakan tahap 1 login": Claude reads the plan and all the done files, does only that step, and reports what changed, step-by-step test instructions and test data.
3. You test. When you say it's OK, Claude writes `step1_done.md`. Start a new session for the next step.
4. When every step is done, Claude gives a final summary with an end-to-end test and offers to delete the folder.

If you ask for a step whose earlier step has no done file, Claude warns you and asks before going on.

For a risky feature (sign-in, permissions, saved data, scores, payments, anything timed), Claude first asks you for two lines of "when ... it should ...", adds the cases you missed, and shows in each report which ones passed, failed or were not run. Before a release it lists how to go back, who gets it first and what to watch.

## Using these skills in other AI tools

The skill folders (`plugins/*/skills/<skill>/`) follow the open Agent Skills format (SKILL.md). Copy a whole skill folder into the other tool's skills directory, for example `.agents/skills/`, `.github/skills/` or `~/.codex/skills/`, depending on the tool. The plugin files (`.claude-plugin/…`) and `/plugin:skill` commands only work in Claude Code.

## Layout

```
.claude-plugin/marketplace.json
plugins/
├── web-ui/
│   ├── .claude-plugin/plugin.json
│   ├── skills/
│   │   ├── text-density/{SKILL.md, references/examples.md}
│   │   ├── image-to-html/{SKILL.md, scripts/measure.py, scripts/compare.py}
│   │   └── motion/{SKILL.md, references/css.md, references/motion-lib.md, references/gsap.md}
│   └── evals/
└── workflow/
    ├── .claude-plugin/plugin.json
    ├── skills/feature-steps/SKILL.md
    └── evals/
```

## Testing

Each plugin has test cases in `evals/`. Each case runs with and without the plugin. These are real model runs and are billed.

```bash
claude plugin eval ./plugins/web-ui --allow-tools Write,Edit,Bash --scaffold
claude plugin eval ./plugins/workflow --allow-tools Write,Edit,Bash --scaffold
```

## Updating

After changing a skill, bump `version` in that plugin's `.claude-plugin/plugin.json` so installed copies update.
