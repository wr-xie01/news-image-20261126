#!/usr/bin/env python3
"""Draw the 26 November 2026 news-image entry: a broadsheet front page.

Six verified stories from Thursday 26 November 2026, drawn with PIL
into a single 1024x1024 PNG. No network, no outside files: every word
and every shape is in this file. One lead story spans the full width,
four stories share a two-by-two grid, and one story closes the page
in a wide strip at the bottom.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 246, 238)
NAVY = (24, 40, 72)
INK = (28, 28, 28)
GREY = (96, 93, 86)
CARD = (255, 255, 255)
CARD_LINE = (208, 200, 184)
RED = (176, 56, 46)
TEAL = (32, 96, 96)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"


def load(path, size):
    return ImageFont.truetype(path, size)


def wrap_text(draw, text, font, width):
    """Greedy word wrap, measured with the real font."""
    lines = []
    current = ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=font) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_mark(draw, kind, x, y, s, color):
    """A small line pictogram inside an s by s box at (x, y)."""
    if kind == "burst":
        # explosion: radiating spikes from a centre
        cx, cy = x + s // 2, y + s // 2
        for dx, dy in [(0, -1), (1, -1), (1, 0), (1, 1), (0, 1),
                       (-1, 1), (-1, 0), (-1, -1)]:
            draw.line([cx + dx * 6, cy + dy * 6,
                       cx + dx * (s // 2), cy + dy * (s // 2)],
                      fill=color, width=3)
        draw.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=color)
    elif kind == "flame":
        # oil drop / flame: teardrop outline with inner drop
        cx = x + s // 2
        draw.polygon([(cx, y + 2), (cx + 13, y + 24), (cx + 9, y + 34),
                      (cx - 9, y + 34), (cx - 13, y + 24)], outline=color,
                     width=3)
        draw.ellipse([cx - 5, y + 20, cx + 5, y + 32], fill=color)
    elif kind == "building":
        # damaged tower: outline, windows, crack
        draw.rectangle([x + 8, y + 4, x + s - 8, y + s - 4], outline=color,
                       width=3)
        for wy in (12, 24):
            for wx in (14, 26):
                draw.rectangle([x + wx, y + wy, x + wx + 6, y + wy + 6],
                               fill=color)
        draw.line([x + s // 2, y + 4, x + s // 2 - 6, y + 18,
                   x + s // 2 + 4, y + 30], fill=color, width=2)
    elif kind == "board":
        # 4x4 chessboard with a knight-ish L
        cell = s // 4
        for r in range(4):
            for c in range(4):
                if (r + c) % 2 == 0:
                    draw.rectangle([x + c * cell, y + r * cell,
                                    x + (c + 1) * cell, y + (r + 1) * cell],
                                   fill=color)
        draw.rectangle([x + cell, y + cell, x + 2 * cell, y + 2 * cell],
                       fill=PAPER, outline=NAVY, width=2)
    elif kind == "storm":
        # cloud with rain: three bumps and three slashes
        draw.ellipse([x + 2, y + 8, x + 22, y + 26], outline=color, width=3)
        draw.ellipse([x + 14, y + 2, x + 36, y + 26], outline=color, width=3)
        draw.ellipse([x + 26, y + 10, x + s - 2, y + 26], outline=color,
                     width=3)
        draw.line([x + 6, y + 26, x + s - 6, y + 26], fill=color, width=3)
        for rx in (10, 20, 30):
            draw.line([x + rx, y + 32, x + rx - 3, y + s - 2], fill=color,
                      width=2)
    elif kind == "factory":
        # sawtooth roof, chimney, door
        draw.polygon([(x + 2, y + 20), (x + 14, y + 8), (x + 26, y + 20),
                      (x + 38, y + 8), (x + s - 2, y + 20),
                      (x + s - 2, y + s - 4), (x + 2, y + s - 4)],
                     outline=color, width=3)
        draw.rectangle([x + s - 12, y + 2, x + s - 6, y + 18], fill=color)
        draw.rectangle([x + s // 2 - 5, y + s - 16, x + s // 2 + 5, y + s - 4],
                       outline=color, width=2)


LEAD = ("KUWAIT", "Drone attack kills two in Kuwait",
        "Two Italian technicians are killed in a drone attack on Kuwait. "
        "Italy and Kuwait blame Iran, which denies it.", "burst")

GRID = [
    ("JIZAN", "Houthis strike Saudi Red Sea port",
     "Houthi fighters hit the port of Jizan and a refinery in southern "
     "Saudi Arabia. The coalition says one is killed and the refinery "
     "briefly shuts; Brent nears $95.", "flame"),
    ("GAZA", "Israel kills Hamas economy minister",
     "Israel says it killed Hamas minister Khaled Abu Nada and his wife "
     "in an overnight strike on Deir al-Balah. Five reported dead in "
     "Gaza.", "building"),
    ("GENEVA", "Chess crown: Game 3 drawn",
     "Gukesh and Sindarov draw a thrilling 60-move Game 3 in Geneva. "
     "The world title match is level at 1.5-1.5, with a rest day on "
     "Friday.", "board"),
    ("NEW YORK", "Thanksgiving storm slams East Coast",
     "A powerful nor'easter hits the US East Coast on Thanksgiving Day: "
     "gusts to 60 mph, coastal flooding, emergencies in New York and New "
     "Jersey.", "storm"),
]

TAIL = ("DHAKA", "140 garment factories shut",
        "At least 140 garment factories close in Bangladesh after workers "
        "reject the new minimum wage. Highways are blocked and police "
        "fire tear gas.", "factory")


def story_card(draw, x0, y0, cw, ch, city, headline, body, icon,
               head_size, body_size, pad=16, max_body=4):
    draw.rectangle([x0, y0, x0 + cw, y0 + ch], fill=CARD,
                   outline=CARD_LINE, width=1)
    kick = load(SANS_B, 15)
    head = load(SERIF_B, head_size)
    text = load(SANS, body_size)
    draw.text((x0 + pad, y0 + 12), city, font=kick, fill=RED, anchor="la")
    draw.line([(x0 + pad, y0 + 34), (x0 + pad + 32, y0 + 34)], fill=RED,
              width=2)
    draw_mark(draw, icon, x0 + cw - pad - 38, y0 + 10, 38, NAVY)
    lines = wrap_text(draw, headline, head, cw - 2 * pad)[:2]
    hy = y0 + 44
    for line in lines:
        draw.text((x0 + pad, hy), line, font=head, fill=INK, anchor="la")
        hy += head_size + 5
    blines = wrap_text(draw, body, text, cw - 2 * pad)[:max_body]
    by = hy + 4
    for line in blines:
        draw.text((x0 + pad, by), line, font=text, fill=INK, anchor="la")
        by += body_size + 6


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead and rules
    d.text((W // 2, 26), "THE WORLD IN ONE DAY",
           font=load(SERIF_B, 58), fill=NAVY, anchor="ma")
    d.line([(36, 102), (W - 36, 102)], fill=NAVY, width=3)
    d.line([(36, 108), (W - 36, 108)], fill=NAVY, width=1)

    # Navy date band
    d.rectangle([36, 122, W - 36, 164], fill=NAVY)
    d.text((W // 2, 143), "THURSDAY  •  26 NOVEMBER 2026",
           font=load(SANS_B, 25), fill=(255, 255, 255), anchor="mm")

    # Subhead
    d.text((W // 2, 190), "Six stories from around the world — in one picture.",
           font=load(SERIF_I, 22), fill=GREY, anchor="ma")

    # Lead story, full width
    story_card(d, 36, 214, W - 72, 132, *LEAD, head_size=30, body_size=18)

    # Two-by-two grid
    gx, gy = 36, 362
    gap = 16
    cw = (W - 2 * gx - gap) // 2
    ch = 186
    for i, story in enumerate(GRID):
        row, col = divmod(i, 2)
        story_card(d, gx + col * (cw + gap), gy + row * (ch + gap),
                   cw, ch, *story, head_size=24, body_size=16,
                   max_body=3)

    # Wide closing strip
    story_card(d, 36, 766, W - 72, 150, *TAIL, head_size=26, body_size=17)

    # Footer
    d.line([(36, 936), (W - 36, 936)], fill=CARD_LINE, width=1)
    d.text((W // 2, 954),
           "All six stories above happened or were first reported on 26 November 2026.",
           font=load(SANS, 15), fill=GREY, anchor="ma")
    d.text((W // 2, 978), "KUWAIT  •  JIZAN  •  GAZA  •  GENEVA  •  NEW YORK  •  DHAKA",
           font=load(SANS_B, 13), fill=TEAL, anchor="ma")

    img.save("entry.png", "PNG")
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
