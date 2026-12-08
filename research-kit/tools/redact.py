#!/usr/bin/env python3
"""Black out rectangles in a screenshot and save a clean copy for the guide.

Usage:
  python3 -E research-kit/tools/redact.py IN.jpg OUT.png --box x0,y0,x1,y1 [--box ...] [--frac] [--width 1400] [--info]
  --box   a rectangle to fill solid grey; pixels by default, or fractions of width/height with --frac
  --width resize the output to this width (keeps aspect ratio; default 1400, 0 = keep size)
  --info  only print the image size and exit
Every box is filled with a flat grey and labelled "redacted" so the reader can see that something was removed.
"""
import os as _os, sys as _sys
# research-kit/tools holds select.py, which would shadow the standard library "select" module
# when this script runs without -I; drop this folder from the import path first.
_HERE = _os.path.dirname(_os.path.abspath(__file__))
_sys.path[:] = [p for p in _sys.path if _os.path.abspath(p or _os.getcwd()) != _HERE]
import argparse
from PIL import Image, ImageDraw

def main():
    a = argparse.ArgumentParser()
    a.add_argument('inp'); a.add_argument('out', nargs='?')
    a.add_argument('--box', action='append', default=[])
    a.add_argument('--frac', action='store_true')
    a.add_argument('--width', type=int, default=1400)
    a.add_argument('--info', action='store_true')
    o = a.parse_args()
    im = Image.open(o.inp).convert('RGB')
    W, H = im.size
    if o.info or not o.out:
        print(f'{o.inp}: {W} x {H}')
        return
    d = ImageDraw.Draw(im)
    for b in o.box:
        x0, y0, x1, y1 = [float(v) for v in b.split(',')]
        if o.frac:
            x0, x1, y0, y1 = x0 * W, x1 * W, y0 * H, y1 * H
        x0, x1 = sorted((max(0, x0), min(W, x1))); y0, y1 = sorted((max(0, y0), min(H, y1)))
        d.rectangle([x0, y0, x1, y1], fill=(150, 150, 150))
        if (x1 - x0) > 60 and (y1 - y0) > 12:
            d.text((x0 + 4, y0 + max(0, (y1 - y0) / 2 - 6)), 'redacted', fill=(255, 255, 255))
    if o.width and W > o.width:
        im = im.resize((o.width, int(H * o.width / W)))
    im.save(o.out, optimize=True)
    print(f'saved {o.out} ({len(o.box)} boxes)')

if __name__ == '__main__':
    main()
