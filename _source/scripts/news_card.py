"""Branded 1200x630 sharing card for a news post.

usage: python3 news_card.py <out.jpg> "<topic>" "<headline>" "<date label>"
The theme uses assets/news/<post-slug>.jpg as the post's og:image when the
post has no featured image.
"""
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
DEEP, DEEPER, SKY, WHITE, MUTED = (31, 49, 73), (22, 36, 58), (109, 167, 236), (255, 255, 255), (191, 208, 228)
ROBOTO = '/usr/share/fonts/truetype/google-fonts/ofl/roboto/Roboto[wdth,wght].ttf'
LOGO = '/home/claude/vf/assets/vertex-freight-logo-white.png'


def font(size, weight=700, width=75):
    f = ImageFont.truetype(ROBOTO, size)
    try:
        axes = {a['name'].decode() if isinstance(a['name'], bytes) else a['name']: a for a in f.get_variation_axes()}
        vals = []
        for a in f.get_variation_axes():
            n = a['name'].decode() if isinstance(a['name'], bytes) else a['name']
            vals.append(width if n.lower().startswith('width') else weight)
        f.set_variation_by_axes(vals)
    except Exception:
        pass
    return f


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


def card(out, topic, headline, date_label):
    img = Image.new('RGB', (W, H), DEEP)
    over = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(over)
    # brand chevrons (as in the site hero), anchored right
    s = H / 860
    ox = W - 1360 * s - 10
    for x0, col, a in ((0, WHITE, 9), (414, SKY, 18), (829, SKY, 31)):
        pts = [(ox + (x0) * s, 0), (ox + (x0 + 531) * s, H / 2), (ox + x0 * s, H), (ox + (x0 + 213) * s, H / 2)]
        d.polygon(pts, fill=col + (a,))
    img = Image.alpha_composite(img.convert('RGBA'), over)
    d = ImageDraw.Draw(img)
    # road strip with lane dashes
    d.rectangle([0, H - 54, W, H], fill=(17, 28, 44))
    d.line([0, H - 54, W, H - 54], fill=(42, 59, 84), width=2)
    x = 0
    while x < W:
        d.rectangle([x, H - 29, x + 46, H - 25], fill=(255, 255, 255, 140))
        x += 96
    # logo
    logo = Image.open(LOGO).convert('RGBA')
    lw = 250
    logo = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)
    img.alpha_composite(logo, (64, 52))
    # topic + headline
    ty = 52 + logo.height + 46
    tf = font(30, 600, 85)
    d.text((66, ty), topic, font=tf, fill=SKY)
    hf_size = 70
    max_w = 760
    while True:
        hf = font(hf_size, 700, 75)
        lines = wrap(d, headline, hf, max_w)
        if len(lines) <= 3 or hf_size <= 50:
            break
        hf_size -= 4
    y = ty + 50
    for ln in lines:
        d.text((64, y), ln, font=hf, fill=WHITE)
        y += int(hf_size * 1.08)
    sf = font(26, 500, 90)
    d.text((66, H - 54 - 50), f'{date_label}   vertexfreight.com.au', font=sf, fill=MUTED)
    img.convert('RGB').save(out, 'JPEG', quality=86, optimize=True, progressive=True)


if __name__ == '__main__':
    card(*sys.argv[1:5])
