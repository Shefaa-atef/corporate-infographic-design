"""Recolour a piece of AI art (PNG with alpha) into one or more palette colours by mapping its luminance:
dark parts -> a shade of the colour, mid -> the colour, highlights -> a tint. Keeps the 3D shading.

usage: python recolor_art.py art.png out_dir 17406D 0F6FC6 0BD0D9 ...
"""
import sys
import numpy as np
from PIL import Image


def hx(h):
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], float)


def recolor(src, out, base):
    im = np.array(Image.open(src).convert('RGBA')).astype(float)
    rgb, a = im[..., :3], im[..., 3:]
    L = (0.299 * rgb[..., 0] + 0.587 * rgb[..., 1] + 0.114 * rgb[..., 2]) / 255.
    m = L[a[..., 0] > 20]
    lo, hi = np.percentile(m, 2), np.percentile(m, 98)
    t = np.clip((L - lo) / (hi - lo + 1e-6), 0, 1)[..., None]
    b = hx(base)
    dark, light = b * 0.45, b + (255 - b) * 0.55
    c = np.where(t < 0.55, dark + (b - dark) * (t / 0.55), b + (light - b) * ((t - 0.55) / 0.45))
    Image.fromarray(np.concatenate([c, a], -1).clip(0, 255).astype(np.uint8)).save(out)


if __name__ == '__main__':
    src, outdir, *cols = sys.argv[1:]
    for c in cols:
        recolor(src, f'{outdir}/art_{c}.png', c)
