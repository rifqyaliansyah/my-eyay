---
name: motion
description: Add animation to an existing web page or app — plain HTML, React, Next.js or Vue — with plain CSS by default and a library (Motion or GSAP) only when an effect needs one and the user agrees. Use this whenever the user asks to add or change animation, motion, transitions, scroll effects, reveal-on-scroll, hover effects, parallax, "bikin lebih hidup", "tambahin animasi", "kasih efek pas di-scroll", or names GSAP, Motion, Framer Motion or AOS, even for a page that was built some other way.
---

# Motion

Animation should make a page feel finished, not busy. The usual AI result is the opposite: every element fades in, everything bounces, a heavy library gets added for one fade, and content stays invisible if a script fails. This skill aims for a few deliberate movements, the lightest engine that can do them, and a page that still works with motion off.

## Language

Ask your questions, write the plan and the report in the language the user used.

## Flow

### 1. Look at the project
- **What kind of project.** Plain HTML (an `index.html` with scripts), React, Next.js (`next` in `package.json`; App Router means `"use client"` for animated components), or Vue/Nuxt. Use the project's own conventions: its CSS approach (Tailwind, CSS modules, plain CSS), file layout and component style.
- **What it already uses.** If an animation library is already installed or loaded (`motion`, `framer-motion`, `gsap`, `@gsap/react`, `motion-v`, `aos`…), use that one. Never add a second animation library.
- **What's on the page.** Sections, hero, cards, lists, accordions, menus, images, stats — the candidates for motion.

### 2. Level
If the user hasn't named one, ask with one short question:
- **Halus / Subtle** — things fade up gently as they scroll into view; hover feedback.
- **Sedang / Medium** — Subtle, plus a hero entrance on load, heading revealed by word, smoother accordions and menus.
- **Heboh / Bold** — Medium, plus at most two signature effects: parallax on large images, a sticky section that steps through content as you scroll, a scroll progress bar, number count-up, a logo marquee.

### 3. Engine
Default is **plain CSS**, because it adds nothing to download and can't break the page. Modern CSS covers more than people expect: load entrances with keyframes, reveal-on-scroll and parallax with scroll-driven animations (`animation-timeline: view()` / `scroll()`, supported in all current major browsers), hover and state transitions, height animation for accordions.

Use a library only when:
- the user names one ("pakai GSAP", "pakai Motion") → use it;
- the project already has one → use it;
- an effect in the plan genuinely can't be done well in CSS → **ask first** in the plan, naming the effect, the library and its weight, and offering a CSS alternative. Examples that justify it: long scroll-scrubbed timelines across many elements (GSAP ScrollTrigger), robust per-letter text splitting on dynamic text (GSAP SplitText), spring physics and exit animations in React/Vue components (Motion).

Weights to quote: Motion's `animate` is a few kB (mini ~3 kB); GSAP core is ~27 kB, plus plugins.

### 4. Plan, then wait
List what will move, section by section, in a few bullets, with the engine (and any library question). Be decisive: pick your recommendation for each effect and mention an alternative in half a line, rather than turning choices into questions. Apart from "ok?", ask at most one question, and only for a library or a choice that changes the result a lot. Technical variants (how a reveal is implemented, exact timings) are yours to decide. Wait for "ok" or changes, even if the user named the level — they want this check so they can drop an effect before it's built. Skip the wait only if they described exactly what should move or said to just do it ("langsung aja", "just do it"). A user's own description or a reference video overrides the level presets (for a video: `ffmpeg -i ref.mp4 -vf fps=6 frames/%03d.png`, then look at the frames to see what moves, in what order and direction).

### 5. Build
Read the reference for the chosen engine before writing code:
- `references/css.md` — plain CSS (default), including React/Next/Vue notes
- `references/motion-lib.md` — Motion (vanilla, React/Next, Vue)
- `references/gsap.md` — GSAP (vanilla, React/Next, Vue)

### 6. Report
What moves where; the engine (and library + version if one was added); where to change speed (one duration/easing variable or constant); and what you couldn't verify (e.g. you didn't watch it in a browser).

## Rules for every engine

- **Fewer, better movements.** Leave body text, nav and footer still. Entrances run once per element and finish within ~0.8 s per group. One signature effect per page is plenty at Bold.
- **Only `transform` and `opacity` for anything tied to scroll or load** (translate, scale, rotate, opacity). Accordion/menu height on click is the one acceptable layout animation.
- **Content is visible if animation can't run.** No script, unsupported CSS, or reduced motion → everything shows in its final state. Never put `opacity: 0` or `invisible` in markup or unconditional CSS waiting for animation code to reveal it; start states live inside the animation (keyframes `from`, `@supports`-guarded scroll timelines, or the library's `from` / `initial`).
- **Reduced motion.** Wrap all movement in `@media (prefers-reduced-motion: no-preference)` (CSS) or the library's equivalent (`gsap.matchMedia`, Motion's `useReducedMotion` / `MotionConfig reducedMotion="user"`).
- **Don't fight existing code.** Keep existing interactions working; animation only smooths them. Don't let a catch-all CSS `transition` (Tailwind's `transition`, `transition-all`) run on properties a library animates.
- **No layout shift.** Splitting text into word spans must not change line breaks; animated elements keep their space.
- **One engine per page**, apart from CSS hover/transition polish, which is fine alongside a library.
