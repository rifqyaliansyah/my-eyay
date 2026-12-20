#!/usr/bin/env python3
"""Measure a design image so the HTML can use exact values instead of eyeballed ones.

Needs Pillow and numpy (pip install pillow numpy).

Commands (all coordinates are image pixels; add --scale 2 for a 2x export to also get CSS px):
  info     IMG                         size, likely scale and design width, page background
  palette  IMG [--region x0,y0,x1,y1] [--top 15]
                                       most common exact colors (hex + share)
  sections IMG                         horizontal bands where the background color changes
  lines    IMG --region x0,y0,x1,y1 [--bg #hex] [--tol 24]
                                       rows of content inside a region (text lines, buttons, cards):
                                       top, bottom, height, left, right, and the gap to the next row
  cols     IMG --region x0,y0,x1,y1 [--bg #hex] [--tol 24]
                                       same, but columns (for card grids, nav items, button pairs)
  pick     IMG x,y [x,y ...]           exact color at points
  crop     IMG --region x0,y0,x1,y1 OUT.png [--zoom 3]
                                       save an enlarged crop to look at small details
"""
import argparse
import sys

try:
    import numpy as np
    from PIL import Image
except ImportError:
    sys.exit("measure.py needs Pillow and numpy: pip install pillow numpy")


def load(path):
    im = Image.open(path).convert("RGB")
    return im, np.asarray(im).astype(np.int16)


def hexc(rgb):
    return "#{:02x}{:02x}{:02x}".format(*[int(v) for v in rgb])


def parse_hex(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], dtype=np.int16)


def region(a, spec):
    if not spec:
        return a, 0, 0
    x0, y0, x1, y1 = [int(v) for v in spec.split(",")]
    return a[y0:y1, x0:x1], x0, y0


def mode_color(px):
    flat = px.reshape(-1, 3)
    keys = (flat[:, 0].astype(np.int32) << 16) | (flat[:, 1].astype(np.int32) << 8) | flat[:, 2].astype(np.int32)
    vals, counts = np.unique(keys, return_counts=True)
    k = int(vals[counts.argmax()])
    return np.array([(k >> 16) & 255, (k >> 8) & 255, k & 255], dtype=np.int16), counts.max() / len(keys)


def css(v, scale):
    return f"{v}px" if scale == 1 else f"{v}px ({v / scale:g} css px)"


def cmd_info(a, args):
    h, w = a.shape[:2]
    border = np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]])
    bg, _ = mode_color(border)
    scale = 2 if w >= 2200 else 1
    common = [320, 360, 375, 390, 393, 412, 414, 428, 430, 768, 820, 834, 1024, 1280, 1366, 1440, 1536, 1600, 1680, 1920]
    css_w = w / scale
    near = min(common, key=lambda c: abs(c - css_w))
    print(f"size: {w}x{h} px")
    print(f"likely scale: {scale}x  ->  design width ~{css_w:g} css px (nearest common width: {near})")
    print(f"page background (from edges): {hexc(bg)}")
    if abs(near - css_w) > 24:
        print("note: width doesn't match a common design width; the image may be cropped or captured at an unusual size")


def cmd_palette(a, args):
    px, _, _ = region(a, args.region)
    flat = px.reshape(-1, 3)
    keys = (flat[:, 0].astype(np.int32) << 16) | (flat[:, 1].astype(np.int32) << 8) | flat[:, 2].astype(np.int32)
    vals, counts = np.unique(keys, return_counts=True)
    order = counts.argsort()[::-1][: args.top]
    total = len(keys)
    for i in order:
        k = int(vals[i])
        share = counts[i] / total * 100
        if share < 0.05:
            break
        print(f"{hexc(((k >> 16) & 255, (k >> 8) & 255, k & 255))}  {share:5.2f}%")
    print("(anti-aliased edge pixels are left out by the share cut-off; text colors can be small shares)")


def cmd_sections(a, args):
    h = a.shape[0]
    bands = []
    cur, start = None, 0
    for y in range(h):
        c, share = mode_color(a[y])
        if share < 0.5:  # mostly content on this row; keep current band
            continue
        if cur is None or np.abs(c - cur).max() > 6:
            if cur is not None:
                bands.append((start, y, cur))
            cur, start = c, y
    bands.append((start, h, cur))
    merged = []
    for b in bands:
        if merged and b[1] - b[0] < 4:  # ignore hairlines (borders), report them separately
            print(f"thin line at y={b[0]} ({b[1] - b[0]}px) color {hexc(b[2])}")
            continue
        merged.append(b)
    for y0, y1, c in merged:
        print(f"y {y0:>5}-{y1:<5} height {css(y1 - y0, args.scale):<22} background {hexc(c)}")


def runs(mask_1d, min_gap):
    idx = np.flatnonzero(mask_1d)
    if len(idx) == 0:
        return []
    out = [[idx[0], idx[0]]]
    for i in idx[1:]:
        if i - out[-1][1] <= min_gap:
            out[-1][1] = i
        else:
            out.append([i, i])
    return [(s, e + 1) for s, e in out]


def content_mask(px, args):
    bg = parse_hex(args.bg) if args.bg else mode_color(px)[0]
    return np.abs(px - bg).max(axis=2) > args.tol, bg


def cmd_lines(a, args):
    px, ox, oy = region(a, args.region)
    m, bg = content_mask(px, args)
    rows = runs(m.any(axis=1), args.merge)
    print(f"background {hexc(bg)}; {len(rows)} row(s) of content")
    for i, (s, e) in enumerate(rows):
        xs = np.flatnonzero(m[s:e].any(axis=0))
        ink = px[s:e][m[s:e]]
        dark = hexc(ink[np.abs(ink - bg).sum(axis=1).argmax()]) if len(ink) else "-"
        gap = f"  gap below {css(rows[i + 1][0] - e, args.scale)}" if i + 1 < len(rows) else ""
        print(f"y {oy + s:>5}-{oy + e:<5} h {css(e - s, args.scale):<20} x {ox + xs[0]}-{ox + xs[-1] + 1} "
              f"(w {css(xs[-1] + 1 - xs[0], args.scale)})  strongest color {dark}{gap}")
    print("text: a line's height here (cap top to descender bottom) is about 0.9-1.0x the font size; "
          "a line without descenders (no g, j, p, q, y) is about 0.72x (cap height)")


def cmd_cols(a, args):
    px, ox, oy = region(a, args.region)
    m, bg = content_mask(px, args)
    cols = runs(m.any(axis=0), args.merge)
    print(f"background {hexc(bg)}; {len(cols)} column(s) of content")
    for i, (s, e) in enumerate(cols):
        ys = np.flatnonzero(m[:, s:e].any(axis=1))
        gap = f"  gap right {css(cols[i + 1][0] - e, args.scale)}" if i + 1 < len(cols) else ""
        print(f"x {ox + s:>5}-{ox + e:<5} w {css(e - s, args.scale):<20} y {oy + ys[0]}-{oy + ys[-1] + 1}{gap}")


def cmd_pick(a, args):
    for p in args.points:
        x, y = [int(v) for v in p.split(",")]
        print(f"{x},{y}: {hexc(a[y, x])}")


def cmd_crop(im, args):
    x0, y0, x1, y1 = [int(v) for v in args.region.split(",")]
    c = im.crop((x0, y0, x1, y1))
    c = c.resize((c.width * args.zoom, c.height * args.zoom), Image.NEAREST)
    c.save(args.out)
    print(f"saved {args.out} ({c.width}x{c.height})")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    for name in ["info", "palette", "sections", "lines", "cols", "pick", "crop"]:
        s = sub.add_parser(name)
        s.add_argument("img")
        s.add_argument("--scale", type=float, default=1)
        if name in ("palette", "lines", "cols", "crop"):
            s.add_argument("--region", required=name != "palette")
        if name == "palette":
            s.add_argument("--top", type=int, default=15)
        if name in ("lines", "cols"):
            s.add_argument("--bg")
            s.add_argument("--tol", type=int, default=24)
            s.add_argument("--merge", type=int, default=2, help="join runs separated by <= this many px")
        if name == "pick":
            s.add_argument("points", nargs="+")
        if name == "crop":
            s.add_argument("out")
            s.add_argument("--zoom", type=int, default=3)
    args = p.parse_args()
    im, a = load(args.img)
    if args.cmd == "crop":
        return cmd_crop(im, args)
    globals()["cmd_" + args.cmd](a, args)


if __name__ == "__main__":
    main()
