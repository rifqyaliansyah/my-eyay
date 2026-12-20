# Plain CSS motion (default engine)

No library. Everything below is guarded so that without support, or with reduced motion on, elements simply show in their final state.

Put the motion CSS in one clearly marked block (a `motion.css` file, a `<style>` block, or the project's global CSS) with the timing variables at the top:

```css
/* ---- Motion ---- */
:root {
  --motion-duration: 0.7s;   /* raise to slow everything down */
  --motion-ease: cubic-bezier(.2,.7,.2,1);
  --motion-distance: 24px;
}
```

## Reveal on scroll (Subtle and up) — default

Entrances play once and stay, which is what people expect. Hiding happens only after the script runs, so without JS everything is visible. This is the default; don't ask the user to choose between this and the scroll-driven variant below.

```css
@media (prefers-reduced-motion: no-preference) {
  .reveal-ready [data-reveal] {
    opacity: 0; transform: translateY(var(--motion-distance));
    transition: opacity var(--motion-duration) var(--motion-ease), transform var(--motion-duration) var(--motion-ease);
    transition-delay: calc(var(--i, 0) * 80ms);
  }
  .reveal-ready [data-reveal].is-in { opacity: 1; transform: none; }
}
```

```js
// Reveal once: elements are hidden only after this script runs, so no JS = everything visible.
(() => {
  if (!("IntersectionObserver" in window) || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const els = document.querySelectorAll("[data-reveal]");
  const io = new IntersectionObserver((entries) => {
    for (const e of entries) if (e.isIntersecting) { e.target.classList.add("is-in"); io.unobserve(e.target); }
  }, { rootMargin: "0px 0px -10% 0px" });
  // Anything already on screen (or above it, e.g. after a jump link) shows immediately.
  els.forEach((el) => (el.getBoundingClientRect().top < innerHeight ? el.classList.add("is-in") : io.observe(el)));
  document.documentElement.classList.add("reveal-ready");
})();
```

Set `style="--i: 1"`, `--i: 2`… on items for the stagger. Load the script at the end of `<body>` (or `defer` in `<head>`).


### Variant: zero-JS scroll-driven reveal

Use only when the page must have no JavaScript at all. The element animates with the scroll position as it enters the viewport.

```css
@keyframes reveal-up {
  from { opacity: 0; transform: translateY(var(--motion-distance)); }
}

@media (prefers-reduced-motion: no-preference) {
  @supports (animation-timeline: view()) {
    [data-reveal] {
      animation: reveal-up linear both;
      animation-timeline: view();
      animation-range: entry 0% entry 90%;
    }
  }
}
```

Stagger items in a group by shifting their range a little:

```css
[data-reveal]:nth-child(2) { animation-range: entry 8% entry 98%; }
[data-reveal]:nth-child(3) { animation-range: entry 16% entry 100%; }
```

Scroll-driven animation follows the scroll position, so scrolling back up past an element plays it in reverse. Because it follows the scroll position, scrolling back up plays it in reverse.

## Hero entrance on load (Medium and up)

```css
@keyframes enter-up { from { opacity: 0; transform: translateY(16px); } }
@media (prefers-reduced-motion: no-preference) {
  [data-enter] { animation: enter-up var(--motion-duration) var(--motion-ease) both; animation-delay: calc(var(--i, 0) * 90ms); }
}
```

### Heading by word
Wrap each word in the markup (static HTML, or `.split(" ").map(...)` in a component), keep spaces outside the inner spans so line breaks don't change:

```html
<h1 class="words"><span class="w"><span style="--i:0">Cucian</span></span> <span class="w"><span style="--i:1">beres,</span></span> …</h1>
```

```css
.words .w { display: inline-block; overflow: clip; vertical-align: top; }
@keyframes word-up { from { transform: translateY(105%); } }
@media (prefers-reduced-motion: no-preference) {
  .words .w > span { display: inline-block; animation: word-up .6s var(--motion-ease) both; animation-delay: calc(var(--i) * 60ms); }
}
```

Give the heading an `aria-label` with the full sentence if the spans make screen readers read it word by word.

## Hover and press (any level)

```css
@media (prefers-reduced-motion: no-preference) {
  .card { transition: translate .25s var(--motion-ease), box-shadow .25s; }
  .card:hover { translate: 0 -4px; }
  .btn:active { scale: .97; }
}
```

Use the individual `translate` / `scale` properties (or Tailwind's `hover:-translate-y-1`, `active:scale-[.97]` with `transition-[translate,scale]`) so they don't clash with keyframe `transform`.

## Accordion / menu height (Medium and up)

Grid trick, works everywhere:

```css
.panel { display: grid; grid-template-rows: 0fr; transition: grid-template-rows .3s var(--motion-ease); }
.panel > div { overflow: hidden; }
.open > .panel { grid-template-rows: 1fr; }
@media (prefers-reduced-motion: reduce) { .panel { transition: none; } }
```

Keep the existing open/close JS; it just toggles the class.

## Bold effects in CSS

- **Parallax** on a large image: `@keyframes drift { from { translate: 0 -40px } to { translate: 0 40px } }` with `animation-timeline: view(); animation-range: cover;` (guarded as above). Keep the distance small.
- **Scroll progress bar**: a fixed bar with `transform-origin: left; animation: grow linear both; animation-timeline: scroll(root);` from `scale: 0 1` to `scale: 1 1`.
- **Sticky stepped section**: a tall wrapper (`height: 300vh`) with a `position: sticky; top: 0` inner, a named `view-timeline` on the wrapper, and each step's keyframes using `animation-range` slices of it. Worth it only for one showcase section.
- **Marquee**: duplicate the row and `@keyframes` a `translate: -50%` loop; pause on hover; no animation under reduced motion.
- **Count-up** needs a few lines of JS (requestAnimationFrame from 0 to the number when in view); the real number must be in the HTML so it shows without JS.

## React / Next.js / Vue

- The CSS above works unchanged: put it in the global stylesheet (Next: `app/globals.css`), add `data-reveal` / `data-enter` / `style={{ "--i": i }}` in JSX or `:style="{ '--i': i }"` in Vue.
- The "reveal once" observer: run it in `useEffect(() => { ... }, [])` (Next: in a `"use client"` component) or Vue's `onMounted`, and disconnect the observer in the cleanup / `onUnmounted`.
- Word splitting: map over the words in the component instead of hand-writing spans.
