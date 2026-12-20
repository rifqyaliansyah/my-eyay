# Adding motion with GSAP

Read this when the user picks an animation level after the page is built, or asks to add animation to a page.

GSAP, including ScrollTrigger and SplitText, is free for commercial use (Webflow's "no charge" license since April 2025).

## Flow

1. **Level.** If the user hasn't said, offer: Halus/Subtle, Sedang/Medium, Heboh/Bold, or none (in their language, one line each, as in the table below).
2. **Plan.** List what will move, section by section, in a few bullets, and wait for "ok" or changes. Do this even when the user already named the level: the user asked for this check so they can drop or change an effect before it's built. Skip it only when they described exactly what should move, or said to just do it. If they described specific animations or sent a reference video, the plan follows that instead of the level presets.
3. **Build** in `script.js` (and the script tags in `index.html`).
4. **Report** what moves where, and how to change speed (the `DURATION` / `EASE` constants at the top of the motion code).

A reference video: if the user sends a screen recording, extract frames (`ffmpeg -i ref.mp4 -vf fps=6 frames/%03d.png`), look at the sequence to see what moves, in which order and direction, and ask about timing only if it can't be seen.

## Levels

| Level | What moves |
|---|---|
| Subtle | Sections and cards fade up a little (y 24px, opacity 0→1) as they enter the viewport, staggered within a group. Nothing else. |
| Medium | Subtle, plus: hero heading reveals by word (SplitText), hero buttons/image follow; hover lift or scale on cards and buttons; smooth open/close for accordions and menus. |
| Bold | Medium, plus at most two of: one pinned section with scroll-scrubbed steps, gentle parallax on large images, number count-up on stats, a marquee/logo strip. Pick what suits the design; don't use all. |

Heavy effects — smooth scrolling (ScrollSmoother or Lenis), 3D/WebGL, SVG morphing, cursor followers, page-transition loaders — only when the user asks for them by name or description.

## Rules

- **Less is better.** Animate entrances once (`once: true`), not on every scroll back. Don't animate every element; leave body text, nav and footer still. Total entrance per group under ~0.8s.
- **Only `transform` and `opacity`** (x, y, scale, rotate, autoAlpha), so it stays smooth on phones. Never animate width, height, top, left, margin or box-shadow on scroll.
- **Content must be visible without JavaScript.** Never hide things in CSS or HTML (`opacity-0`, `invisible`) waiting for JS. Set start states only inside GSAP (`gsap.from` / `fromTo`), so if a script fails to load, the page simply shows everything.
- **Respect reduced motion.** Wrap everything in `gsap.matchMedia()` so users with "reduce motion" on get no movement.
- **Don't fight the page's own JS.** Accordions/menus keep working without GSAP; GSAP only makes the open/close smoother.
- **Don't let CSS transitions fight GSAP.** Tailwind's `transition` / `transition-all` also transition opacity and transform, so GSAP and CSS animate the same property and elements get stuck half-visible. On anything GSAP animates, use narrow transitions for hover (`transition-[translate,border-color,background-color]`), never the catch-all.
- **Hand back to CSS after entrances.** End reveal tweens with `clearProps: "all"` so GSAP's leftover inline `transform`/`translate` doesn't block Tailwind hover utilities like `hover:-translate-y-1`.
- **No layout shift**: SplitText must not change line breaks; call `SplitText.create(el, { type: "words", mask: "words" })` after fonts load (`document.fonts.ready`).

## Script tags (end of body, before script.js)

```html
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.1/dist/gsap.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.1/dist/ScrollTrigger.min.js"></script>
<!-- only if words/letters animate -->
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.1/dist/SplitText.min.js"></script>
```

(Check for a newer GSAP version if you can and pin it; keep all GSAP files on the same version.)

## Skeleton for script.js

```js
// ---- Motion (GSAP) ----
const DURATION = 0.7;          // seconds; raise to slow everything down
const EASE = "power2.out";

if (window.gsap) {
  gsap.registerPlugin(ScrollTrigger, ...(window.SplitText ? [SplitText] : []));
  const mm = gsap.matchMedia();

  mm.add("(prefers-reduced-motion: no-preference)", () => {
    // Subtle: fade up groups as they enter
    gsap.utils.toArray("[data-reveal]").forEach((group) => {
      const items = group.querySelectorAll("[data-reveal-item]");
      gsap.from(items.length ? items : group, {
        y: 24, autoAlpha: 0, duration: DURATION, ease: EASE, stagger: 0.08, clearProps: "all",
        scrollTrigger: { trigger: group, start: "top 85%", once: true },
      });
    });

    // Medium: hero heading by word
    const h = document.querySelector("[data-split]");
    if (h && window.SplitText) {
      document.fonts.ready.then(() => {
        const split = SplitText.create(h, { type: "words", mask: "words" });
        gsap.from(split.words, { yPercent: 100, duration: DURATION, ease: EASE, stagger: 0.05 });
      });
    }
  });
}
```

Mark elements in the HTML with `data-reveal`, `data-reveal-item` and `data-split` rather than relying on class names, so motion stays separate from styling.
