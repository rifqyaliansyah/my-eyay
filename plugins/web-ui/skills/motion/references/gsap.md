# GSAP

The most complete engine: long scroll-scrubbed timelines, pinning (ScrollTrigger), robust text splitting (SplitText). Free, including all plugins, for commercial use (Webflow's "no charge" license since April 2025). Heavier than the alternatives (core ~27 kB), so use it only when the user asked for it, the project already has it, or they approved it in the plan.

## GSAP-specific rules

- Animate x, y, scale, rotate, autoAlpha only on scroll.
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

## React / Next.js

```bash
npm i gsap @gsap/react
```

```jsx
"use client";               // Next.js App Router
import { useRef } from "react";
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import { useGSAP } from "@gsap/react";
gsap.registerPlugin(useGSAP, ScrollTrigger);

export function Features({ children }) {
  const scope = useRef(null);
  useGSAP(() => {
    const mm = gsap.matchMedia();
    mm.add("(prefers-reduced-motion: no-preference)", () => {
      gsap.from("[data-reveal-item]", {
        y: 24, autoAlpha: 0, duration: 0.7, ease: "power2.out", stagger: 0.08, clearProps: "all",
        scrollTrigger: { trigger: scope.current, start: "top 85%", once: true },
      });
    });
  }, { scope });            // selectors stay inside this component; cleanup is automatic
  return <section ref={scope}>{children}</section>;
}
```

## Vue / Nuxt

```js
import { onMounted, onUnmounted, ref } from "vue";
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
gsap.registerPlugin(ScrollTrigger);

const root = ref(null);
let ctx;
onMounted(() => {
  ctx = gsap.context(() => {
    gsap.matchMedia().add("(prefers-reduced-motion: no-preference)", () => {
      gsap.from("[data-reveal-item]", { y: 24, autoAlpha: 0, stagger: 0.08, clearProps: "all",
        scrollTrigger: { trigger: root.value, start: "top 85%", once: true } });
    });
  }, root.value);
});
onUnmounted(() => ctx?.revert());
```

In Nuxt, run GSAP code only on the client (`onMounted` already does).
