---
name: image-to-html
description: Rebuild a web page or UI from an image (screenshot, mockup, Figma export, photo of a design) as responsive HTML + Tailwind CSS (CDN) + vanilla JS, as close to the image as possible. Use this whenever the user shares or points to a design image and wants it turned into code — "bikin seperti gambar ini", "convert this screenshot to HTML", "slice desain ini", "recreate this landing page", "make it look exactly like the mockup" — even if they don't say Tailwind or HTML.
---

# Image to HTML

The user wants the page in the image, built as real code they can open in a browser and check by eye. Two things matter to them more than anything:

1. **Faithful, not approximate.** Match the layout, spacing, sizes, colors, type and text of the image as closely as you can.
2. **No slop.** Anything you can't reproduce faithfully — an illustration, a photo, an intricate decoration — becomes a clean, labelled placeholder. A wobbly hand-drawn SVG "version" of an illustration or a random gradient standing in for artwork is worse than an honest grey box, because the user has to find it and remove it.

## Language

Write your report, and any notes or comments you add, in the language the user used. Text that appears in the design is copied exactly as written in the image, in whatever language it is.

## Output

```
index.html   ← markup + Tailwind via CDN (+ a <style type="text/tailwindcss"> block for theme values)
script.js    ← all interactivity (vanilla JS)
style.css    ← only if something truly can't be done with Tailwind utilities; usually omitted
```

Start `index.html` from this head:

```html
<!DOCTYPE html>
<html lang="<language of the design's text>">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title><page title from the design></title>
  <script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"></script>
  <!-- Google Fonts link for the chosen font(s) -->
  <style type="text/tailwindcss">
    @theme {
      --font-sans: "<Font>", ui-sans-serif, system-ui, sans-serif;
      --color-brand: #......;   /* colors sampled from the image */
    }
  </style>
</head>
```

Load Lucide for icons only if the design has icons: `<script src="https://unpkg.com/lucide@<version>"></script>` with a pinned version (check the current one if you can; otherwise use `@latest` and tell the user to pin it), then `<i data-lucide="menu"></i>` in the markup and `lucide.createIcons()` in `script.js`.

## Workflow

### 1. Study the image before writing code
Look at the whole image, then section by section, and work out:
- **Width and scale.** Estimate the design's width (common: 1440 or 1280 desktop, 390 or 375 mobile). If the image is a 2× export, halve the measurements.
- **Layout grid.** Container max width, side padding, columns, gaps. Measure relative sizes; don't eyeball "looks about medium".
- **Type.** Font family (identify the closest Google Font if the user didn't name one; if the image is plainly a system font such as DejaVu Sans, Arial or Segoe UI, use that font in a normal fallback stack instead of loading Google Fonts), sizes, weights, line heights, letter spacing for each text style. List them once and reuse.
- **Colors.** Sample backgrounds, text, borders, buttons; put the brand colors in `@theme` so they're consistent.
- **Components** that repeat (cards, buttons, nav items) so you build each once.
- **Interactive parts**: nav, mobile menu, tabs, accordions/FAQ, sliders/carousels, dropdowns, modals.
- **Assets**: sort every visual into icon / simple decoration / complex artwork (see step 2).

If the user gave several images (desktop + mobile, or interaction states), treat each as the spec for that size or state.

### 2. Decide what to build and what to placeholder

| In the image | What to do |
|---|---|
| Text | Copy it exactly, including line breaks that matter and capitalization. Don't rewrite, shorten or "improve" it. |
| Icons | Closest Lucide icon at the same size and stroke. If no icon is a reasonable match (a custom brand glyph), use a placeholder. |
| Simple decoration you can reproduce faithfully: solid or two-stop gradients, circles, rounded shapes, lines, dots, simple waves, shadows | CSS/Tailwind, or a short inline SVG. |
| Complex decoration: organic blobs with detail, textures, patterns with many parts, 3D shapes | Placeholder. |
| Photos, illustrations, logos, avatars, product shots, charts drawn as images | Placeholder. |

When in doubt, placeholder. A placeholder is a box with the exact size and position (and corner radius) of the original, a light neutral fill, and a small centered label saying what goes there and its size:

```html
<div class="flex aspect-[4/3] w-full max-w-[480px] items-center justify-center rounded-2xl bg-neutral-200 text-sm text-neutral-500">
  Illustration 480×360
</div>
```

On a dark background, use a faint translucent fill (e.g. `bg-white/5` with a dashed border) so the placeholder doesn't glare.

Logos: if the mark is just a few basic shapes you can reproduce exactly (a rounded square with a ring, a circle with a letter), build it in CSS and keep the brand name as text. Anything more detailed gets a placeholder ("Logo 120×32"). If the user supplied the actual asset files, use them instead of placeholders.

**Content the image doesn't show** — collapsed FAQ answers, the other tab's panel, the prices behind the other side of a Monthly/Yearly toggle, pages behind nav links — is not yours to write. Put a short visible marker in the design's language (e.g. `[Jawaban belum ada di desain]`, `[Monthly price]`) and list it under placeholders. A value you can derive from what's visible (e.g. a monthly price from a stated "-20%") may be filled in, but list it under guesses.

### 3. Build mobile-first and responsive
Responsiveness is required even when the user sent only a desktop image.

- Build with Tailwind's breakpoints (base = mobile, `md:` ≥768px, `lg:` ≥1024px, `xl:` ≥1280px) so the design's desktop size looks exactly like the image, and smaller screens adapt.
- If a mobile image was given, match it. If not, design the mobile version yourself the way a careful designer would: stack columns, keep the same hierarchy and spacing rhythm scaled down, turn the nav into a hamburger menu, make wide rows scroll or wrap, keep tap targets ≥44px, and never let anything overflow horizontally at 360px.
- Use semantic HTML (`header`, `nav`, `main`, `section`, `footer`, real `button`s and `a`s) and alt text on images; it costs nothing and keeps the code usable.

### 4. Make the interactive parts work
In `script.js`, wire up every part that's clearly interactive in the design: mobile menu open/close (with `aria-expanded`), tabs, accordions/FAQ, sliders/carousels (with prev/next and swipe-friendly scrolling), dropdowns, modals (close on Esc and backdrop click). Keep it plain JS, no frameworks. Hover and focus styles go in Tailwind classes; match hover states if an image shows them, otherwise add subtle ones consistent with the design.

### 5. Self-review against the image
The user checks the result by eye themselves and asked not to have automatic screenshot comparison, so don't install browsers, render screenshots or measure pixels — it costs a lot of time for what they will check anyway. Instead, give the code a careful read against the image: go section by section comparing your markup to the image — spacing, alignment, font sizes and weights, colors, border radius, shadows, text content, icon choice, order of elements. Fix differences you find. Then make sure there's no horizontal overflow on small screens and that every interactive part responds.

### 6. Report
Keep it short, in the user's language:

```markdown
## Done: index.html + script.js
Open index.html in a browser.

### Guesses to check
- Font: guessed "Plus Jakarta Sans" (closest match to the image)
- Design width assumed 1440px
- Mobile layout designed by me (no mobile image): nav → hamburger, features stacked in 1 column
- Brand blue sampled as #2563EB

### Placeholders to replace
- Hero illustration (480×360)
- Logo (120×32), 3 testimonial avatars (48×48)
- Background blob behind pricing (too detailed to reproduce cleanly)

### Interactive
- Mobile menu, FAQ accordion, testimonial slider

Note: the Tailwind Play CDN is meant for development; switch to a Tailwind build before going live.
```

The "Guesses" and "Placeholders" lists are what the user will check by hand, so be honest and specific there.
