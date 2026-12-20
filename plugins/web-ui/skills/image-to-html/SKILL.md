---
name: image-to-html
description: Rebuild a web page or UI from one or more images (screenshot, mockup, Figma export, desktop + mobile, interaction states, several pages) as responsive HTML + Tailwind CSS (CDN) + vanilla JS, as close to the image as possible, with optional GSAP animation afterwards. Use this whenever the user shares or points to a design image and wants it turned into code — "bikinin seperti gambar ini", "convert this screenshot to HTML", "slice desain ini", "recreate this landing page", "make it pixel perfect" — even if they don't say Tailwind or HTML. Also use it when they ask to add animation/motion/GSAP to a page built this way.
---

# Image to HTML

The user wants the page in the image built as real code they can open in a browser and check by eye. What matters most to them:

1. **Faithful, not approximate.** Exact layout, spacing, sizes, colors, type and text.
2. **No slop.** Anything you can't reproduce faithfully — an illustration, a photo, an intricate decoration, content the image doesn't show — becomes a clean, labelled placeholder. A wobbly SVG imitation of an illustration or invented text is worse than an honest grey box, because the user has to find it and remove it.

The biggest difference between "looks similar" and "looks the same" is measuring instead of guessing, so this skill ships a measuring script and expects you to use it.

## Language

Write your report and notes in the language the user used. Text that appears in the design is copied exactly as written in the image, in whatever language it is.

## Output

```
index.html     ← markup + Tailwind via CDN + a small <style type="text/tailwindcss"> theme block
script.js      ← all interactivity (and animation, if added)
assets/        ← where the user drops real images; placeholders point here
```

Several pages → one HTML file per page (`index.html`, `about.html`, …) sharing one `script.js`; header and footer markup identical on every page.

Start each HTML file from this head:

```html
<!DOCTYPE html>
<html lang="<language of the design's text>">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title><page title from the design></title>
  <meta name="description" content="<one sentence from the design's own text>">
  <script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"></script>
  <!-- Google Fonts link for the chosen font(s), if any -->
  <style type="text/tailwindcss">
    @theme {
      --font-sans: "<Font>", ui-sans-serif, system-ui, sans-serif;
      --color-brand: #......;   /* exact colors measured from the image */
    }
    /* placeholder boxes; in the components layer so utilities like hidden / lg:block still win */
    @layer components {
      .ph{display:flex;align-items:center;justify-content:center;background:#e5e5e5;color:#737373;font:500 14px/1.3 system-ui,sans-serif;text-align:center;padding:8px}
      .ph.dark{background:rgb(255 255 255 / .06);color:rgb(255 255 255 / .55);outline:1px dashed rgb(255 255 255 / .25);outline-offset:-1px}
    }
  </style>
</head>
```

Load Lucide for icons only if the design has icons: `<script src="https://unpkg.com/lucide@<version>"></script>` with a pinned version (check the current one if you can; otherwise `@latest` and tell the user to pin it), `<i data-lucide="menu"></i>` in markup, `lucide.createIcons()` in `script.js`.

## Workflow

### 1. Read all the images
Several images are one design: a mobile image is the spec for small screens, a state image (open menu, hover, modal, other tab) is the spec for that state, separate pages share header/footer. Note which is which before anything else.

### 2. Measure with the script
`scripts/measure.py` sits next to this SKILL.md (call it by its full path). It reads the image file directly with Pillow + numpy (`pip install pillow numpy` if missing), so it's fast and needs no browser:

```bash
python scripts/measure.py info design.png                 # size, scale (1x/2x), design width, page background
python scripts/measure.py sections design.png             # section bands + their background colors, divider lines
python scripts/measure.py palette design.png --top 15     # exact colors and how common they are
python scripts/measure.py lines design.png --region x0,y0,x1,y1   # text lines/rows: top, height, x-extent, gaps, ink color
python scripts/measure.py cols  design.png --region x0,y0,x1,y1   # columns: card widths and gutters, nav item spacing
python scripts/measure.py pick design.png 640,120 300,880 # exact color at points (button fill, border, text)
python scripts/measure.py crop design.png --region x0,y0,x1,y1 zoom.png --zoom 3   # enlarge a detail, then look at it
```

Add `--scale 2` for a 2× export to get CSS px. Use it like this:
- `info` + `sections` first, for the page skeleton: width, container, section heights and backgrounds.
- `palette` for the color tokens; put brand, text, muted text, border and surface colors in `@theme`.
- For each section, `lines` on the text block and `cols` on any grid. **Line-height** = distance from one line's top to the next line's top. **Font size**: a line with descenders measures about 0.9–1.0× the font size; caps without descenders about 0.72×; cross-check with the line-height (body text usually 1.4–1.6, headings 1.0–1.2). **Padding/margins** = distances between measured edges.
- `crop` whenever something is small or unclear: icons, borders, shadows, button corners, small text. Look at the crop instead of guessing.

Note: in `sections`, rows filled mostly by white cards show the card color, so a "white band" inside a tinted section is usually a card row.

### 3. Write down the spec
Before coding, write a short spec for yourself: design width, container width and side padding, the type styles (size / weight / line-height / letter-spacing / color for each), colors, radii, shadows, and per-section measurements. Build from that, so each value is decided once.

### 4. Decide what to build and what to placeholder

| In the image | What to do |
|---|---|
| Text | Copy exactly, including capitalization and meaningful line breaks. Don't rewrite or "improve" it. |
| Icons | Closest Lucide icon at the measured size and stroke width. No reasonable match (custom glyph) → placeholder. |
| Simple decoration you can reproduce faithfully: flat or two-stop gradients, circles, rounded shapes, lines, dots, simple waves, shadows | CSS/Tailwind, or a short inline SVG. |
| Logo made of a few basic shapes (rounded square with a ring, a circle with a letter) | CSS, brand name as text. Anything more detailed → placeholder. |
| Complex decoration (detailed blobs, textures, many-part patterns, 3D), photos, illustrations, avatars, product shots, charts drawn as images | Placeholder. |
| Content the image doesn't show: collapsed FAQ answers, other tabs' panels, the other side of a Monthly/Yearly toggle, pages behind links | Visible marker text in the design's language (`[Jawaban belum ada di desain]`, `[Monthly price]`), listed in the report. A value derivable from what's visible (a monthly price from a stated "-20%") may be filled in, listed as a guess. |

When in doubt, placeholder.

**Placeholders the user can replace by dropping in a file.** Use a real `<img>` pointing into `assets/` with a descriptive file name, the exact size, and `data-placeholder` holding the label. While the file is missing, `script.js` swaps it for a labelled box. Once the user adds the file, the real image shows with no code change:

```html
<img src="assets/hero-illustration.png" alt="<what it shows>" width="576" height="464"
     data-placeholder="Ilustrasi 576×464" class="aspect-[576/464] w-full rounded-[28px] object-cover">
```

```js
// Placeholders: show a labelled box until the real file exists in assets/
document.querySelectorAll("img[data-placeholder]").forEach((img) => {
  const swap = () => {
    const box = document.createElement("div");
    box.className = img.className + " ph" + (img.dataset.tone === "dark" ? " dark" : "");
    box.textContent = img.dataset.placeholder;
    box.setAttribute("role", "img");
    box.setAttribute("aria-label", img.alt);
    img.replaceWith(box);
  };
  if (img.complete && img.naturalWidth === 0) swap();
  else img.addEventListener("error", swap, { once: true });
});
```

On dark backgrounds add `data-tone="dark"`. Background images in CSS (a decoration behind a section) use a positioned `<img>` placeholder the same way.

### 5. Build: exact values, mobile-first, responsive
- **Use the measured numbers.** When a value isn't on Tailwind's scale, use an arbitrary value: `text-[46px]`, `leading-[1.05]`, `tracking-[-1.5px]`, `gap-[22px]`, `max-w-[1200px]`, `rounded-[28px]`, `bg-[#13132b]`. Rounding 46px to `text-5xl` (48px) is how "close" turns into "off".
- **Responsive is required**, even with only a desktop image. Base styles = mobile, then `md:` (≥768), `lg:` (≥1024), `xl:` (≥1280), so the design width looks exactly like the image. With a mobile image, match it. Without one, design mobile like a careful designer: stack columns, keep hierarchy, scale type down (headings roughly 60–70% of desktop), nav → hamburger, wide rows wrap or scroll, tap targets ≥44px, nothing overflows at 360px.
- **Semantic HTML**: `header`, `nav`, `main`, `section`, `footer`, real `button`s and `a`s, alt text, visible focus styles. Cheap, and it keeps the code usable.

### 6. Make the interactive parts work
In `script.js`, wire up everything clearly interactive: mobile menu (`aria-expanded`, closes on Esc and link click), tabs, accordions/FAQ, sliders/carousels (prev/next, scroll-snap, swipe), dropdowns, toggles, modals (Esc and backdrop close). Plain JS. Match hover/active states if an image shows them; otherwise add subtle ones in the design's spirit.

### 7. Self-review: the AI-tell checklist
The user checks by eye, so before reporting, go section by section against the image and specifically check the things that make a rebuild look "AI-made":
- line-height and letter-spacing of headings (headings are usually tighter than you'd default to)
- button and input heights, padding, and corner radius
- icon size and stroke width
- thin borders: present, right color (often very light), right side
- shadows: none where there are none, soft where they're soft
- text color shades (headings vs body vs muted are usually three different colors)
- alignment: left edges line up across sections; columns end together
- spacing between sections matches the measured bands
- nothing overflows or gets cut off at 360px; long words and numbers wrap or fit

Don't install browsers, render screenshots or compare pixels in this normal mode — the user checks by eye and prefers the speed. Careful mode (below) is the exception.

### 8. Report
Short, in the user's language:

```markdown
## Selesai: index.html + script.js
Buka index.html di browser.

### Tebakan yang perlu dicek
- Font: "Plus Jakarta Sans" (paling mirip). Kandidat lain: "Manrope", "DM Sans"
- Lebar desain 1440px; versi mobile saya rancang sendiri (nav → hamburger, kartu 1 kolom)
- Harga bulanan $30 dihitung dari label "-20%"

### Gambar yang perlu ditaruh di folder assets/
- assets/hero-illustration.png — 576×464
- assets/logo.svg — 120×32
- assets/avatar-1.jpg, avatar-2.jpg, avatar-3.jpg — 48×48

### Konten yang belum ada di desain
- Jawaban FAQ 2–4

### Interaktif
- Menu mobile, FAQ accordion, slider testimoni

Catatan: Tailwind CDN untuk pengembangan; ganti ke build Tailwind sebelum live.

Mau ditambah animasi? Halus / Sedang / Heboh / Tidak usah
```

Fonts: when you're not sure of the font, give your pick plus 2 alternatives from Google Fonts. If the image is plainly a system font (DejaVu Sans, Arial, Segoe UI, SF Pro), use it in a normal fallback stack instead of loading Google Fonts.

The animation question at the end is always one line. Skip it if the user already said they want or don't want animation.

## Careful mode (mode teliti)

Only when the user asks for it ("mode teliti", "pixel perfect banget", "bandingkan dengan gambarnya"). After step 7:

```bash
pip install playwright pillow numpy && python -m playwright install chromium   # once, if missing
python scripts/compare.py index.html design.png --width 1440 [--scale 2] --out compare/
```

It renders the page at the design width, writes `side-by-side.png` and `diff.png`, and lists which horizontal bands differ most. Look at the flagged bands (crop them with `measure.py crop` on both images), fix what's actually off, and run it again. Two rounds is usually enough. Placeholders and text antialiasing always differ a little; judge by eye, not by the percentage. If the CDN can't load where you run it, the render will be unstyled — say so instead of "fixing" a false difference.

## Animation

When the user picks a level, or asks to add animation/motion/GSAP, read `references/motion.md` and follow it.
