"""OG image and touch icon for The Patch, drawn in code. No brand marks."""
import os, sys
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("PATCH_OUT", os.path.dirname(H))
T = lambda n, s: ImageFont.truetype(f"{H}/ttf/{n}.ttf", s)
FONT, MONO, SERIF = "anton-latin-400-normal", "ibm-plex-mono-latin-600-normal", "source-serif-4-latin-400-normal"
W, Hh = 1200, 630
BG, INK, HI, MUTED = (16, 16, 16), (242, 242, 238), (255, 176, 0), (163, 163, 155)
im = Image.new("RGB", (W, Hh), BG); d = ImageDraw.Draw(im)
# a patch bay: two rows of eight jacks, one cable
xs = [760 + i * 54 for i in range(8)]
d.rounded_rectangle([720, 90, 1178, 300], 10, fill=(35, 35, 35))
for y in (145, 245):
    for x in xs:
        d.ellipse([x - 17, y - 17, x + 17, y + 17], fill=(10, 10, 10), outline=MUTED, width=4)
a, b = xs[1], xs[6]
pts = [(a + (b - a) * t / 60, 145 + (100 * t / 60) + 1000 * (t / 60) * (1 - t / 60)) for t in range(61)]
d.line(pts, fill=HI, width=13, joint="curve")
for x, y in (pts[0], pts[-1]):
    d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=HI)
d.text((56, 70), "THE", font=T(FONT, 130), fill=INK)
d.text((56, 206), "PATCH", font=T(FONT, 130), fill=HI)
d.text((60, 400), "Fixing what breaks in a club:", font=T(SERIF, 34), fill=INK)
d.text((60, 446), "sound, decks, lights, video.", font=T(SERIF, 34), fill=INK)
n = [f"  -  {v} {w}" for v, w in zip(sys.argv[1:], ("ROWS", "SOURCES"))]
d.text((60, 540), "PATCH.COLD.FYI" + "".join(n), font=T(MONO, 22), fill=MUTED)
im.save(f"{OUT}/og.png", optimize=True)
ic = Image.new("RGB", (180, 180), BG); di = ImageDraw.Draw(ic)
di.text((56, 22), "P", font=T(FONT, 110), fill=HI)
ic.save(f"{OUT}/apple-touch-icon.png")
print("og ok")
