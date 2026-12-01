"""The hub's tile cover (1200x630): the title over a grid of the ten rebuilds' own covers."""

import os

from PIL import Image, ImageDraw, ImageFont

H = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(H, "..")
NAMES = [
    "usaid",
    "usaid-www",
    "usaid-archives",
    "neglecteddiseases",
    "dec",
    "ecd",
    "usaid-ddl",
    "usaid-results",
    "usaid-roadmaps",
    "usaid-idea",
]
W, Hh, BAR = 1200, 630, 210
im = Image.new("RGB", (W, Hh), "#14213d")
tw, th = W // 5, (Hh - BAR) // 2
for i, n in enumerate(NAMES):
    t = Image.open(os.path.join(R, "public", "covers", n + ".jpg")).convert("RGB")
    s = (
        max(tw / t.width, th / t.height) * 1.0
        if n == "usaid"
        else (th / (t.height * 0.78))
    )
    t = t.resize((round(t.width * s), round(t.height * s)))
    x0 = (
        0 if n == "usaid" else t.width - tw - round(t.width * 0.03)
    )  # the screenshots sit on the right of each cover
    t = t.crop((x0, round(t.height * 0.08), x0 + tw, round(t.height * 0.08) + th))
    im.paste(t, ((i % 5) * tw, BAR + (i // 5) * th))
d = ImageDraw.Draw(im)
for x in range(1, 5):
    d.line([(x * tw, BAR), (x * tw, Hh)], fill="#14213d", width=3)
d.line([(0, BAR + th), (W, BAR + th)], fill="#14213d", width=3)
d.rectangle([0, BAR - 6, W, BAR], fill="#a8431c")
G = "/System/Library/Fonts/Supplemental/Georgia Bold.ttf"
S = "/System/Library/Fonts/HelveticaNeue.ttc"
d.text((48, 34), "USAID, Rebuilt", font=ImageFont.truetype(G, 76), fill="white")
d.text(
    (50, 132),
    "Ten websites, document libraries and data dashboards, rebuilt from the Wayback Machine",
    font=ImageFont.truetype(S, 27),
    fill="#dfe6f3",
)
im.save(os.path.join(R, "cover", "usaid-rebuilt-cover.jpg"), quality=84)
