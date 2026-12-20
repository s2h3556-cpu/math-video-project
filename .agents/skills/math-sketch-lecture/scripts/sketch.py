"""Reusable hand-drawn math layers in pixel coordinates. Run for a test frame."""
import argparse
import math
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from matplotlib.font_manager import FontProperties
from matplotlib.mathtext import MathTextParser

INK, BLUE, OCHRE = "#393833", "#495b8f", "#b7742b"


@lru_cache(maxsize=3)
def _sheet(w, h, seed):
    rng = np.random.default_rng(seed)
    tone = rng.normal(0, 3.0, (h, w)).astype("f")
    for grain, weight in [(8, 1.3), (110, 2.4)]:
        noise = rng.normal(0, weight, (h // grain + 1, w // grain + 1))
        tone += np.asarray(Image.fromarray(noise.astype("f")).resize((w, h), Image.Resampling.BICUBIC))
    return Image.fromarray(np.clip(tone[:, :, None] + np.float32([245, 242, 229]), 0, 255).astype("uint8"))


def paper(w=1920, h=1080, seed=24):
    return _sheet(w, h, seed).copy()


def stroke(im, points, color=INK, width=3, progress=1., seed=0, wobble=0.85):
    """Draw a prefix by arc length. Keep vertices exact and use a stable object seed."""
    p = np.asarray(points, dtype=float)
    if len(p) < 2 or progress <= 0:
        return
    vectors = np.diff(p, axis=0)
    lengths = np.linalg.norm(vectors, axis=1)
    left = min(progress, 1.) * lengths.sum()
    rng = np.random.default_rng(seed)
    draw = ImageDraw.Draw(im, "RGBA")
    for a, v, length in zip(p, vectors, lengths):
        if left <= 0:
            break
        if length == 0:
            continue
        normal = np.array([-v[1], v[0]]) / length
        n = max(1, math.ceil(length / 10))
        delta = rng.normal(0, wobble, n + 1)
        delta[0] = delta[-1] = 0
        q = a + np.linspace(0, 1, n + 1)[:, None] * v + delta[:, None] * normal
        for start, end in zip(q, q[1:]):
            if left <= 0:
                break
            t = min(1., left * n / length)
            finish = start + (end - start) * t
            draw.line([tuple(start), tuple(finish)], fill=color, width=width)
            left -= length / n


def crayon(im, vertices, color, seed=0):
    """Shaded, clipped polygon. Grain stays attached to its bounding box."""
    p = np.asarray(vertices, dtype=float)
    x, y = np.floor(p.min(axis=0)).astype(int)
    w, h = np.ceil(p.max(axis=0)).astype(int) - [x, y] + 1
    mask = Image.new("L", (w, h))
    ImageDraw.Draw(mask).polygon(list(map(tuple, p - [x, y])), fill=255)
    rng = np.random.default_rng(seed)
    yy, xx = np.ogrid[:h, :w]
    hatch = rng.normal(0, 22, w + h)[((xx + yy) // 3)]
    density = np.clip(144 + hatch + rng.normal(0, 36, (h, w)), 0, 255)
    alpha = Image.fromarray(np.where(np.asarray(mask), density, 0).astype("uint8"))
    im.paste(color, (x, y, x+w, y+h), alpha)


@lru_cache(maxsize=64)
def _font(path, size):
    font = ImageFont.truetype(str(path), size)
    try:
        axes = font.get_variation_axes()
    except OSError:
        return font
    if len(axes) == 1 and axes[0]["minimum"] <= 440 <= axes[0]["maximum"]:
        font.set_variation_by_axes([440])
    return font


def label(im, center, text, size=42, color=INK, font="malgun.ttf"):
    ImageDraw.Draw(im).text(center, text, font=_font(font, size), fill=color, anchor="mm")


_parser = MathTextParser("agg")


@lru_cache(maxsize=96)
def _formula(tex, size):
    prop = FontProperties(size=size, math_fontfamily="stix")
    run = _parser.parse(f"${tex}$", dpi=72, prop=prop)
    return Image.fromarray(np.asarray(run.image).copy())


def formula(im, center, tex, size=74, color=INK):
    mask = _formula(tex, size)
    x, y = (round(c - s / 2) for c, s in zip(center, mask.size))
    im.paste(color, (x, y, x + mask.width, y + mask.height), mask)


def example(progress=1., font="malgun.ttf"):
    """Five triangular rows and a complementary copy, then reveal the arithmetic."""
    im = paper()
    step = 102
    for row in range(5):
        for col in range(6):
            second = col > row
            if second and progress < (6 - col) / 10:
                continue
            key = row * 6 + col
            center = np.array([305 + col * step, 321 + row * step])
            a = np.linspace(0, 2 * np.pi, 73)
            rng = np.random.default_rng(key)
            radius = 36 + rng.normal(0, .65, len(a)) + np.sin(3*a + key)
            ring = center + np.column_stack([np.cos(a), np.sin(a)]) * radius[:, None]
            ring[-1] = ring[0]
            color = OCHRE if second else BLUE
            crayon(im, ring, color, seed=key)
            stroke(im, ring, color, 2, seed=key)
    formula(im, (1340, 375), r"1+2+3+4+5", 80, BLUE)
    if progress >= .5:
        for start, end, center, value in [
            ((254, 229), (866, 229), (560, 174), "6"),
            ((207, 270), (207, 780), (161, 525), "5"),
        ]:
            d = np.array([0, 10]) if start[1] == end[1] else np.array([10, 0])
            stroke(im, [start, end], width=2, progress=(progress-.5)*5)
            if progress >= .7:
                for pt in (start, end):
                    stroke(im, [pt-d, pt+d], width=2)
                formula(im, center, value, 58)
    if progress < .5:
        caption = "같은 모양을 하나 더 만들어 빈 곳에 끼워 볼까요?"
    elif progress < .8:
        caption = "한 줄에 여섯 개씩, 다섯 줄이 됐어요."
    else:
        formula(im, (1340, 590), r"=\frac{6\times5}{2}=15", 90)
        stroke(im, [(1458, 673), (1564, 668)], OCHRE, 5, (progress-.8)*5)
        caption = "두 묶음을 합쳐서 30개니까, 한 묶음은 15개예요."
    label(im, (960, 984), caption, font=font)
    return im


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--progress", type=float, default=1.)
    parser.add_argument("--font", default="malgun.ttf")
    args = parser.parse_args()
    if not 0 <= args.progress <= 1:
        parser.error("progress must be in [0, 1]")
    frame = example(args.progress, args.font)
    with args.output.open("xb") as target:
        frame.save(target, format="PNG")
