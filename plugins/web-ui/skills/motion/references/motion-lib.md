# Motion (motion.dev)

Small, MIT-licensed, built on the browser's Web Animations API. Good for springs, staggered sequences and — in React/Vue — enter/exit animations of components. Check the current version (`npm view motion version`) and pin it.

## Plain HTML

```html
<script src="https://cdn.jsdelivr.net/npm/motion@<version>/dist/motion.js"></script>
```

```js
// ---- Motion ----
const DURATION = 0.7;
const { animate, inView, stagger } = window.Motion || {};

if (animate && !matchMedia("(prefers-reduced-motion: reduce)").matches) {
  inView("[data-reveal]", (el) => {
    const items = el.querySelectorAll("[data-reveal-item]");
    animate(items.length ? items : el, { opacity: [0, 1], y: [24, 0] },
      { duration: DURATION, delay: stagger(0.08), ease: [0.2, 0.7, 0.2, 1] });
  }, { margin: "0px 0px -10% 0px" });
}
```

`inView` runs the callback once per element by default (return a function from the callback only if you want an exit animation). Start states are inside `animate` (`[0, 1]`), so without the script everything is visible.

## React / Next.js

Use whatever the project imports: `motion/react` (current) or `framer-motion` (older projects; same API). In Next.js App Router, animated components need `"use client"`.

```jsx
"use client";
import { motion, MotionConfig } from "motion/react";

export function Reveal({ children, i = 0 }) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 24 }}
      whileInView={{ opacity: 1, y: 0 }}
      viewport={{ once: true, margin: "0px 0px -10% 0px" }}
      transition={{ duration: 0.7, delay: i * 0.08, ease: [0.2, 0.7, 0.2, 1] }}
    >
      {children}
    </motion.div>
  );
}

// Once, near the root: honours the OS "reduce motion" setting for every motion component.
<MotionConfig reducedMotion="user">{/* app */}</MotionConfig>
```

`initial` hides content during server rendering until hydration. For above-the-fold content where that delay matters, prefer the CSS load entrance (`references/css.md`) or `initial={false}`.

Hover/tap: `whileHover={{ y: -4 }}`, `whileTap={{ scale: 0.97 }}`. Accordions: `AnimatePresence` with `initial={{ height: 0, opacity: 0 }}` / `animate={{ height: "auto", opacity: 1 }}` / `exit` back.

## Vue / Nuxt

Package `motion-v` (Motion for Vue):

```vue
<script setup>
import { motion } from "motion-v";
</script>

<template>
  <motion.div
    :initial="{ opacity: 0, y: 24 }"
    :while-in-view="{ opacity: 1, y: 0 }"
    :in-view-options="{ once: true }"
    :transition="{ duration: 0.7 }"
  >
    <slot />
  </motion.div>
</template>
```

Wrap the app in `MotionConfig` with `reduced-motion="user"`. In Nuxt use the `motion-v/nuxt` module if the project has Nuxt.
