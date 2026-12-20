#!/usr/bin/env python3
"""Mode teliti / careful mode: render the built page and compare it with the design image.

Only run this when the user asked for careful mode. It needs Playwright with Chromium:
  pip install playwright pillow numpy && python -m playwright install chromium

Usage:
  python compare.py index.html design.png --width 1440 [--scale 1] [--out compare/]

Writes to --out:
  render.png         the page rendered at the design width (full page)
  side-by-side.png   design (left) and render (right) at the same scale
  diff.png           where they differ (bright = different)
and prints, per horizontal band of the design, how much differs, so you know where to look.
"""
import argparse
import os
import sys

try:
    import numpy as np
    from PIL import Image, ImageChops
except ImportError:
    sys.exit("compare.py needs Pillow and numpy: pip install pillow numpy")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("html")
    p.add_argument("design")
    p.add_argument("--width", type=int, required=True, help="design width in CSS px")
    p.add_argument("--scale", type=float, default=1, help="design image scale (2 for a 2x export)")
    p.add_argument("--out", default="compare")
    p.add_argument("--bands", type=int, default=12)
    p.add_argument("--wait", type=int, default=1500, help="ms to wait for CDN scripts and fonts")
    p.add_argument("--browser-path", help="use an installed Chrome/Chromium instead of Playwright's own")
    args = p.parse_args()

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        sys.exit("Playwright is missing. Install it with:\n  pip install playwright\n  python -m playwright install chromium")

    os.makedirs(args.out, exist_ok=True)
    render_path = os.path.join(args.out, "render.png")
    url = "file://" + os.path.abspath(args.html)
    with sync_playwright() as pw:
        try:
            browser = pw.chromium.launch(executable_path=args.browser_path) if args.browser_path else pw.chromium.launch()
        except Exception as e:
            sys.exit(f"Could not start Chromium ({e}).\nRun: python -m playwright install chromium")
        page = browser.new_page(viewport={"width": args.width, "height": 900}, device_scale_factor=args.scale)
        failed = []
        page.on("requestfailed", lambda r: failed.append(r.url))
        page.goto(url)
        page.wait_for_timeout(args.wait)
        overflow = page.evaluate("document.documentElement.scrollWidth") > args.width
        page.screenshot(path=render_path, full_page=True)
        browser.close()
    if failed:
        print("WARNING: these files failed to load, so the render may be unstyled:", *failed, sep="\n  ")
    if overflow:
        print(f"WARNING: page is wider than {args.width}px (horizontal overflow)")

    design = Image.open(args.design).convert("RGB")
    render = Image.open(render_path).convert("RGB")
    if render.width != design.width:
        render = render.resize((design.width, round(render.height * design.width / render.width)))
    print(f"design height {design.height}px, render height {render.height}px "
          f"(difference {render.height - design.height:+d}px)")

    h = max(design.height, render.height)
    side = Image.new("RGB", (design.width * 2 + 20, h), "white")
    side.paste(design, (0, 0))
    side.paste(render, (design.width + 20, 0))
    side.save(os.path.join(args.out, "side-by-side.png"))

    hh = min(design.height, render.height)
    d = ImageChops.difference(design.crop((0, 0, design.width, hh)), render.crop((0, 0, design.width, hh)))
    a = np.asarray(d).max(axis=2)
    Image.fromarray(np.clip(a.astype(np.int32) * 4, 0, 255).astype(np.uint8)).save(os.path.join(args.out, "diff.png"))

    print("share of clearly different pixels per band (top to bottom):")
    step = max(1, hh // args.bands)
    for y in range(0, hh, step):
        band = a[y:y + step] > 40
        pct = band.mean() * 100
        flag = "  <-- look here" if pct > 8 else ""
        print(f"  y {y:>5}-{min(y + step, hh):<5} {pct:5.1f}%{flag}")
    print(f"open {args.out}/side-by-side.png and crop the flagged bands to see what is off. "
          "Placeholders and text antialiasing always show up a little; judge by eye, not by the number.")


if __name__ == "__main__":
    main()
