# -*- coding: utf-8 -*-
"""Иконки Elenco: страница текста, на которой одна реплика скрыта (как в режиме «Свои реплики»).
python3 tools/make_icons.py app/icons"""
import sys, os
from PIL import Image, ImageDraw

STAGE = (20, 18, 16); PAGE = (236, 226, 205); INK = (42, 35, 24); AMBER = (232, 163, 61)
MASK = (43, 38, 32); MASK2 = (64, 56, 46); BLUE = (62, 108, 158); RED = (182, 71, 63)

def draw(size, safe=0.62, rounded=True):
    S = 1024  # рисуем крупно, потом уменьшаем
    im = Image.new('RGBA', (S, S), STAGE + (255,))
    d = ImageDraw.Draw(im)
    w = int(S * safe); h = int(w * 1.12)
    if h > S * 0.8: h = int(S * 0.8); w = int(h / 1.12)
    x0 = (S - w) // 2; y0 = (S - h) // 2
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=int(w * 0.07), fill=PAGE)
    pad = int(w * 0.13); lh = int(h * 0.095); gap = int(h * 0.075)
    rows = [(RED, 0.78, 'text'), (AMBER, 1.0, 'mask'), (RED, 0.62, 'text'), (BLUE, 0.84, 'text')]
    y = y0 + int(h * 0.205)
    for color, frac, kind in rows:
        bx = x0 + pad
        d.rectangle([bx, y - int(lh * 0.15), bx + int(w * 0.035), y + lh + int(lh * 0.15)], fill=color)
        tx = bx + int(w * 0.09); tw = int((x0 + w - pad - tx) * frac)
        if kind == 'mask':
            box = [tx - int(w * 0.02), y - int(lh * 0.35), x0 + w - pad + int(w * 0.02), y + lh + int(lh * 0.35)]
            m = Image.new('RGBA', (box[2] - box[0], box[3] - box[1]), MASK + (255,))
            md = ImageDraw.Draw(m)
            step = max(6, int(w * 0.045))
            for k in range(-m.height, m.width + m.height, step * 2):
                md.polygon([(k, m.height), (k + step, m.height), (k + step + m.height, 0), (k + m.height, 0)], fill=MASK2)
            mk = Image.new('L', m.size, 0); ImageDraw.Draw(mk).rounded_rectangle([0, 0, m.width - 1, m.height - 1], radius=int(lh * 0.35), fill=255)
            im.paste(m, (box[0], box[1]), mk)
            y += lh + gap + int(lh * 0.5)
        else:
            d.rounded_rectangle([tx, y + int(lh * 0.2), tx + tw, y + lh - int(lh * 0.2)], radius=int(lh * 0.3), fill=INK)
            y += lh + gap
    if rounded:
        mk = Image.new('L', (S, S), 0); ImageDraw.Draw(mk).rounded_rectangle([0, 0, S - 1, S - 1], radius=int(S * 0.22), fill=255)
        out = Image.new('RGBA', (S, S), (0, 0, 0, 0)); out.paste(im, (0, 0), mk); im = out
    return im.resize((size, size), Image.LANCZOS)

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '.'
    os.makedirs(out, exist_ok=True)
    for s in (192, 512): draw(s, 0.66, rounded=False).save(os.path.join(out, 'icon-%d.png' % s))
    draw(512, 0.5, rounded=False).save(os.path.join(out, 'icon-maskable-512.png'))
    draw(180, 0.62, rounded=False).convert('RGB').save(os.path.join(out, 'apple-touch-icon.png'))
    draw(64, 0.72, rounded=True).save(os.path.join(out, 'favicon-64.png'))
    print('ok')
