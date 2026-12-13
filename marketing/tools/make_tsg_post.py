"""Make a Trace Solutions Global feed post (1080x1350 JPEG) from a real website screenshot.

Usage:
  python3 -I marketing/tools/make_tsg_post.py OUT.jpg SCREENSHOT.jpg "KICKER" "Headline line 1|line 2" "Footer line" [phone]

The look follows the website palette: paper #FCFBF6, navy #012228, green #158A49, coral #E4572E.
Pass "phone" as the last argument for a tall phone screenshot (shown in a phone frame);
otherwise the screenshot is shown in a browser window.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FONT = "/usr/share/fonts/truetype/google-fonts/ofl/dmsans/DMSans[opsz,wght].ttf"
PAPER, NAVY, GREEN, CORAL, MINT, INK2 = "#FCFBF6", "#012228", "#158A49", "#E4572E", "#CDEFD9", "#4A5D60"
W, H = 1080, 1350


def font(size, weight=700):
    f = ImageFont.truetype(FONT, size)
    try:
        f.set_variation_by_axes([14, weight])
    except Exception:
        pass
    return f


def rounded(im, r):
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, im.size[0] - 1, im.size[1] - 1), r, fill=255)
    out = Image.new("RGBA", im.size)
    out.paste(im, (0, 0), m)
    return out


def shadow(canvas, box, r, blur=28, offset=18, alpha=70):
    sh = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    x0, y0, x1, y1 = box
    ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + offset, x1, y1 + offset), r, fill=(1, 34, 40, alpha))
    canvas.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))


def make(out, shot, kicker, headline, footer, phone=False):
    c = Image.new("RGBA", (W, H), PAPER)
    d = ImageDraw.Draw(c)
    # soft brand circle, like the site hero
    d.ellipse((620, -260, 1340, 460), fill=MINT)
    # kicker
    d.line((72, 112, 112, 112), fill=CORAL, width=4)
    d.text((126, 96), kicker.upper(), font=font(26, 700), fill=CORAL)
    # headline
    y = 150
    for line in headline.split("|"):
        d.text((70, y), line, font=font(74, 800), fill=NAVY)
        y += 86
    top = y + 34
    bottom = H - 190
    src = Image.open(shot).convert("RGB")
    if phone:
        ph_h = bottom - top
        ph_w = int(ph_h * 0.49)
        x0 = (W - ph_w) // 2
        scr = src.resize((ph_w - 28, int(src.size[1] * (ph_w - 28) / src.size[0])), Image.LANCZOS)
        scr = scr.crop((0, 0, scr.size[0], ph_h - 28))
        shadow(c, (x0, top, x0 + ph_w, top + ph_h), 54)
        d.rounded_rectangle((x0, top, x0 + ph_w, top + ph_h), 54, fill=NAVY)
        c.alpha_composite(rounded(scr.convert("RGBA"), 42), (x0 + 14, top + 14))
    else:
        bw = W - 140
        bar = 46
        scr_h = bottom - top - bar
        scr = src.resize((bw, int(src.size[1] * bw / src.size[0])), Image.LANCZOS)
        scr = scr.crop((0, 0, bw, min(scr_h, scr.size[1])))
        scr_h = scr.size[1]
        win = Image.new("RGBA", (bw, bar + scr_h), "#FFFFFF")
        wd = ImageDraw.Draw(win)
        wd.rectangle((0, 0, bw, bar), fill=NAVY)
        for i, col in enumerate(("#FB7250", "#F5A623", "#2DBE6C")):
            wd.ellipse((22 + i * 26, 16, 36 + i * 26, 30), fill=col)
        wd.rounded_rectangle((120, 10, bw - 120, 36), 13, fill="#0B3A40")
        wd.text((140, 13), "tracesolutionsglobal.com", font=font(17, 500), fill="#A9C4C6")
        win.paste(scr, (0, bar))
        win = rounded(win, 22)
        y0 = top + max(0, (bottom - top - win.size[1]) // 2)
        shadow(c, (70, y0, 70 + bw, y0 + win.size[1]), 22)
        c.alpha_composite(win, (70, y0))
    # footer band
    d.rectangle((0, H - 150, W, H), fill=NAVY)
    mark = Image.open(os.path.join(ROOT, "assets/logo/mark.png")).convert("RGBA")
    mark = mark.resize((int(mark.size[0] * 58 / mark.size[1]), 58), Image.LANCZOS)
    c.alpha_composite(mark, (70, H - 104))
    d.text((70 + mark.size[0] + 18, H - 106), "TRACE SOLUTIONS GLOBAL", font=font(28, 800), fill="#FFFFFF")
    d.text((70 + mark.size[0] + 18, H - 68), footer, font=font(24, 500), fill="#9FD9B6")
    pill = "Build your free concept"
    pw = d.textlength(pill, font=font(24, 700)) + 48
    d.rounded_rectangle((W - 70 - pw, H - 101, W - 70, H - 49), 26, fill=CORAL)
    d.text((W - 70 - pw + 24, H - 90), pill, font=font(24, 700), fill="#FFFFFF")
    c.convert("RGB").save(out, quality=90)


if __name__ == "__main__":
    a = sys.argv[1:]
    make(a[0], a[1], a[2], a[3], a[4], len(a) > 5 and a[5] == "phone")
