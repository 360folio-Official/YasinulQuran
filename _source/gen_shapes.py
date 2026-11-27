"""Bake particle target shapes for the hero into assets/js/shapes.js.

Each shape is N points in [-1,1]^2 (y up), sampled from a mask with extra weight on edges
so silhouettes read crisply. Stored as base64 Uint16 (x,y pairs). Also writes the recoloured
logo PNGs used by the nav and footer.

Run:  python -I _source/gen_shapes.py   (from D:/Games/YasinUlQuran)
"""
import base64, math, random, struct, os
from PIL import Image, ImageDraw, ImageFilter, ImageChops

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "_source", "media")
N = 7000
S = 1000  # mask canvas
random.seed(7)


def logo_mask():
    im = Image.open(os.path.join(SRC, "2022-06-cropped-logo-square-1.jpg")).convert("RGB")
    im = im.resize((S, S), Image.LANCZOS)
    m = Image.new("L", im.size, 0)
    px, mp = im.load(), m.load()
    for y in range(S):
        for x in range(S):
            r, g, b = px[x, y]
            # blue ink: blue clearly above red/green
            if b > 90 and b - r > 45:
                mp[x, y] = 255
    return m


def bez(p0, p1, p2, p3, n=40):
    pts = []
    for i in range(n + 1):
        t = i / n
        a = (1 - t) ** 3; b = 3 * (1 - t) ** 2 * t; c = 3 * (1 - t) * t * t; d = t ** 3
        pts.append((a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1]))
    return pts


def book_mask():
    m = Image.new("L", (S, S), 0); d = ImageDraw.Draw(m)
    # left page: spine (500,600)->(500,300); top edge curls to the left
    left = [(500, 640)] + bez((500, 330), (420, 270), (250, 260), (110, 330)) + [(110, 330), (110, 640)] \
        + bez((110, 640), (250, 580), (420, 590), (500, 640))[1:]
    right = [(x if False else 1000 - x, y) for x, y in left]
    d.polygon(left, fill=255); d.polygon(right, fill=255)
    # text lines carved into pages
    for i in range(7):
        y0 = 360 + i * 36
        d.line([(150, y0 + 10), (460, y0 - 8)], fill=0, width=6)
        d.line([(850, y0 + 10), (540, y0 - 8)], fill=0, width=6)
    d.line([(500, 300), (500, 650)], fill=0, width=10)
    # rehal (X stand)
    d.line([(250, 640), (720, 900)], fill=255, width=34)
    d.line([(750, 640), (280, 900)], fill=255, width=34)
    d.rectangle([(150, 900), (850, 930)], fill=255)
    return m


def mosque_mask():
    m = Image.new("L", (S, S), 0); d = ImageDraw.Draw(m)
    # onion dome
    dome = []
    for i in range(81):
        t = i / 80
        y = 560 - t * 330
        w = 210 * math.sin(math.pi * min(1, t * 1.15)) ** 0.8 * (1 - t ** 3) + 4
        dome.append((500 - w, y))
    dome = dome + [(1000 - x, y) for x, y in reversed(dome)]
    d.polygon(dome, fill=255)
    d.rectangle([(280, 555), (720, 590)], fill=255)          # drum band
    d.rectangle([(220, 590), (780, 900)], fill=255)          # hall
    d.rectangle([(160, 900), (840, 935)], fill=255)          # plinth
    # arched door + windows carved
    d.rectangle([(445, 740), (555, 900)], fill=0); d.ellipse([(445, 690), (555, 790)], fill=0)
    for cx in (320, 680):
        d.rectangle([(295, 680) if cx == 320 else (655, 680), (345, 790) if cx == 320 else (705, 790)], fill=0)
        d.ellipse([(cx - 25, 655), (cx + 25, 705)], fill=0)
    # minarets
    for x0 in (70, 860):
        d.rectangle([(x0, 330), (x0 + 70, 935)], fill=255)
        d.rectangle([(x0 - 14, 420), (x0 + 84, 445)], fill=255)
        d.rectangle([(x0 - 14, 600), (x0 + 84, 625)], fill=255)
        d.polygon([(x0 - 6, 330), (x0 + 35, 220), (x0 + 76, 330)], fill=255)
    # finial crescent
    d.line([(500, 230), (500, 160)], fill=255, width=10)
    d.ellipse([(462, 90), (538, 166)], fill=255); d.ellipse([(478, 82), (550, 154)], fill=0)
    return m


def drop_mask():
    m = Image.new("L", (S, S), 0); d = ImageDraw.Draw(m)
    cx, cy, r = 500, 610, 270
    pts = []
    for i in range(241):
        a = -math.pi / 2 + (i / 240) * 2 * math.pi
        x = cx + r * math.cos(a); y = cy + r * math.sin(a)
        pts.append((x, y))
    # merge circle with a pointed tip
    d.ellipse([(cx - r, cy - r), (cx + r, cy + r)], fill=255)
    d.polygon(bez((cx - 248, cy - 105), (cx - 170, cy - 300), (cx - 30, cy - 390), (cx, cy - 520))
              + bez((cx, cy - 520), (cx + 30, cy - 390), (cx + 170, cy - 300), (cx + 248, cy - 105))
              + [(cx, cy)], fill=255)
    # highlight carved
    d.arc([(cx - 190, cy - 190), (cx + 190, cy + 190)], 120, 200, fill=0, width=26)
    return m


def crescent_mask():
    m = Image.new("L", (S, S), 0); d = ImageDraw.Draw(m)
    d.ellipse([(130, 130), (870, 870)], fill=255)
    d.ellipse([(300, 70), (960, 730)], fill=0)
    # 8-point star (two squares)
    cx, cy, r = 700, 520, 95
    for rot in (0, math.pi / 4):
        sq = [(cx + r * math.cos(rot + k * math.pi / 2), cy + r * math.sin(rot + k * math.pi / 2)) for k in range(4)]
        d.polygon(sq, fill=255)
    return m


def sample(mask, n=N, edge_share=0.42):
    mask = mask.point(lambda v: 255 if v > 127 else 0)
    er = mask.filter(ImageFilter.MinFilter(7))
    edge = ImageChops.subtract(mask, er)
    def pts(img):
        w, h = img.size; data = img.load()
        return [(x, y) for y in range(0, h) for x in range(0, w) if data[x, y]]
    inner, edges = pts(mask), pts(edge)
    ne = int(n * edge_share)
    out = random.choices(edges, k=ne) + random.choices(inner, k=n - ne)
    random.shuffle(out)
    xs = [p[0] for p in out]; ys = [p[1] for p in out]
    cx = (min(xs) + max(xs)) / 2; cy = (min(ys) + max(ys)) / 2
    span = max(max(xs) - min(xs), max(ys) - min(ys)) / 2
    res = []
    for x, y in out:
        x += random.random() - .5; y += random.random() - .5
        nx = (x - cx) / span; ny = -(y - cy) / span
        res.append((nx, ny))
    return res


def pack(points):
    q = lambda v: max(0, min(65535, int((v * 0.98 + 1) / 2 * 65535)))
    buf = b"".join(struct.pack("<HH", q(x), q(y)) for x, y in points)
    return base64.b64encode(buf).decode()


def write_logos():
    im = Image.open(os.path.join(SRC, "2022-06-cropped-logo-square-1.jpg")).convert("RGB").resize((768, 768), Image.LANCZOS)
    for name, col in (("logo-parch.png", (243, 234, 215)), ("logo-gold.png", (217, 178, 106)), ("logo-ink.png", (19, 33, 27))):
        out = Image.new("RGBA", im.size, (0, 0, 0, 0)); po, pi = out.load(), im.load()
        for y in range(im.size[1]):
            for x in range(im.size[0]):
                r, g, b = pi[x, y]
                a = max(0, min(255, int((b - r - 20) * 3.2)))
                if a: po[x, y] = (*col, a)
        out = out.crop(out.getbbox())
        out.thumbnail((256, 256), Image.LANCZOS)
        out.save(os.path.join(ROOT, "assets", "img", name), optimize=True)


if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "assets", "js"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "assets", "img"), exist_ok=True)
    shapes = {"logo": logo_mask(), "book": book_mask(), "mosque": mosque_mask(), "drop": drop_mask(), "crescent": crescent_mask()}
    preview = Image.new("L", (S * 5 // 2, S // 2))
    lines = ["/* generated by _source/gen_shapes.py: particle targets, base64 Uint16 x,y pairs in [-1,1] */",
             "window.YQ_SHAPES={n:%d," % N]
    for i, (k, m) in enumerate(shapes.items()):
        preview.paste(m.resize((S // 2, S // 2)), (i * S // 2, 0))
        lines.append('%s:"%s",' % (k, pack(sample(m))))
    lines.append("};")
    open(os.path.join(ROOT, "assets", "js", "shapes.js"), "w").write("\n".join(lines))
    preview.save(os.path.join(ROOT, "_source", "shapes-preview.png"))
    write_logos()
    print("ok")
