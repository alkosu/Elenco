# -*- coding: utf-8 -*-
"""Кадры для Google Play: подпись сверху + скриншот в рамке (1080x1920), и feature graphic 1024x500.
python3 tools/store/compose.py <папка со скриншотами> <папка для результата>"""
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

STAGE = (20, 18, 16); PAGE = (236, 226, 205); AMBER = (232, 163, 61); DIM = (168, 159, 143)
FONT = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
CAPF = '/usr/share/fonts/truetype/google-fonts/ofl/firasans/FiraSans-Bold.ttf'  # есть кириллица
SERIF = '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'

CAPTIONS = {
 'en': ['Your lines stay hidden until you say them', 'Pick your role in any script', 'Notes right in the text', 'Hints when you need them', 'Check yourself in any order'],
 'es': ['Tus réplicas, ocultas hasta que las digas', 'Elige tu papel en cualquier texto', 'Notas dentro del texto', 'Pistas cuando las necesitas', 'Ponte a prueba en cualquier orden'],
 'ru': ['Ваши реплики скрыты, пока вы их не скажете', 'Выберите роль в любом тексте', 'Заметки прямо в тексте', 'Подсказки, когда они нужны', 'Проверяйте себя в любом порядке'],
}
TAGLINE = {'en': 'Learn your lines. Rehearse with your company.', 'es': 'Aprende tu papel. Ensaya con tu compañía.', 'ru': 'Учите роль. Репетируйте с труппой.'}

def wrap(d, text, font, width):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def rounded(im, r):
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, im.height - 1], radius=r, fill=255)
    out = Image.new('RGBA', im.size, (0, 0, 0, 0)); out.paste(im, (0, 0), m); return out

def frame(shot, caption):
    W, H = 1080, 1920
    c = Image.new('RGB', (W, H), STAGE); d = ImageDraw.Draw(c)
    f = ImageFont.truetype(CAPF, 78)
    lines = wrap(d, caption.upper(), f, W - 140)
    y = 110
    for ln in lines:
        d.text(((W - d.textlength(ln, font=f)) / 2, y), ln, font=f, fill=PAGE); y += 96
    d.rectangle([W / 2 - 50, y + 18, W / 2 + 50, y + 26], fill=AMBER)
    top = y + 80
    s = Image.open(shot).convert('RGB')
    sw = 820; sh = int(s.height * sw / s.width)
    s = s.resize((sw, sh), Image.LANCZOS)
    avail = H - top + 60
    if sh > avail: s = s.crop((0, 0, sw, avail)); sh = avail
    # рамка телефона
    bx = (W - sw) // 2 - 22
    phone = Image.new('RGBA', (sw + 44, sh + 44 + 60), (0, 0, 0, 0))
    ImageDraw.Draw(phone).rounded_rectangle([0, 0, phone.width - 1, phone.height - 1], radius=70, fill=(8, 7, 6, 255), outline=(58, 51, 43, 255), width=3)
    phone.paste(rounded(s, 48), (22, 22), rounded(s, 48))
    shadow = Image.new('RGBA', (phone.width + 120, phone.height + 120), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle([60, 80, phone.width + 60, phone.height + 60], radius=70, fill=(0, 0, 0, 170))
    shadow = shadow.filter(ImageFilter.GaussianBlur(30))
    c.paste(shadow, (bx - 60, top - 60), shadow)
    c.paste(phone, (bx, top), phone)
    return c

def feature(shot, lang):
    W, H = 1024, 500
    c = Image.new('RGB', (W, H), STAGE); d = ImageDraw.Draw(c)
    d.text((70, 120), 'ELENCO', font=ImageFont.truetype(FONT, 120), fill=AMBER)
    f2 = ImageFont.truetype(SERIF, 30)
    y = 300
    for ln in wrap(d, TAGLINE[lang], f2, 480):
        d.text((74, y), ln, font=f2, fill=PAGE); y += 42
    s = Image.open(shot).convert('RGB')
    sw = 330; s = s.resize((sw, int(s.height * sw / s.width)), Image.LANCZOS).crop((0, 0, sw, 470))
    ph = Image.new('RGBA', (sw + 24, 520), (0, 0, 0, 0))
    ImageDraw.Draw(ph).rounded_rectangle([0, 0, ph.width - 1, ph.height + 60], radius=40, fill=(8, 7, 6, 255), outline=(58, 51, 43, 255), width=2)
    r = rounded(s, 28); ph.paste(r, (12, 12), r)
    c.paste(ph, (W - ph.width - 80, 40), ph)
    return c

if __name__ == '__main__':
    src, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    for lang, caps in CAPTIONS.items():
        for i, cap in enumerate(caps, 1):
            frame(os.path.join(src, '%s-%d.png' % (lang, i)), cap).save(os.path.join(out, 'phone-%s-%d.png' % (lang, i)))
        feature(os.path.join(src, '%s-1.png' % lang), lang).save(os.path.join(out, 'feature-%s.png' % lang))
    print('ok')
