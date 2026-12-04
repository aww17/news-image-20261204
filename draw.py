#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news front page (1024x1024 PNG).

Renders entry.png with Pillow only: white page, navy text, one red accent.
Run: python3 draw.py  (writes entry.png next to this file)
"""
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))

NAVY = (26, 42, 74)
RED = (185, 28, 28)
GREY = (90, 100, 116)
LIGHT = (210, 216, 224)
WHITE = (255, 255, 255)

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

W = H = 1024
MARGIN = 48

MASTHEAD = "THE WORLD IN ONE PAGE"
DATE_LINE = "FRIDAY 4 DECEMBER 2026"
STANDFIRST = "The day in seven stories"

# (kicker, headline, fact) — all first reported on Friday 4 December 2026.
STORIES = [
    ("HAVANA",
     "Mystery plane drops leaflets over Havana",
     "A small plane drops anti-government leaflets over Havana; Cuba scrambles fighter jets."),
    ("KAMCHATKA",
     "Shiveluch volcano erupts in Kamchatka",
     "Shiveluch erupts after months of tremors, sending an ash column 10 km into the sky."),
    ("NEW DELHI",
     "India's central bank lifts rates to 6%",
     "The Reserve Bank of India raises its repo rate by 50 basis points to 6.00%."),
    ("JAKARTA",
     "Papua riot death toll reaches 64",
     "Police say two days of riots over Papua independence killed 64 and displaced thousands."),
    ("VIENNA",
     "Austria set to extend service to 9 months",
     "Austria's parties back extending service for men to nine months from January."),
    ("WASHINGTON",
     "Second judge blocks Trump's memorial arch",
     "Judge Chutkan blocks Trump's memorial arch, a second legal barrier to the project."),
    ("JERUSALEM",
     "Eisenkot vows to form Israeli government",
     "Ex-army chief Eisenkot says he will unveil a new government next week."),
]

FOOTER = ("All events of Friday 4 December 2026.  "
          "Sources: AP, Reuters, The Hindu, WION, Times Now, USGS.")


def font(path, size):
    return ImageFont.truetype(path, size)


def centered(draw, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text(((W - w) / 2, y), text, font=fnt, fill=fill)
    return fnt.getbbox(text)[3]


def wrap(draw, text, fnt, max_width):
    """Wrap text to fit max_width, returning a list of lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_story(draw, y, kicker, headline, fact, f_kicker, f_head, f_fact,
               lead=False):
    """Draw one story block starting at y; return the y after the block."""
    text_w = W - 2 * MARGIN
    draw.text((MARGIN, y), kicker, font=f_kicker, fill=RED)
    y += 26
    head_size = 33 if lead else 29
    f_head = font(FONT_BOLD, head_size)
    draw.text((MARGIN, y), headline, font=f_head, fill=NAVY)
    y += 42 if lead else 38
    lines = wrap(draw, fact, f_fact, text_w)
    for line in lines:
        draw.text((MARGIN, y), line, font=f_fact, fill=NAVY)
        y += 25
    return y


def main():
    img = Image.new("RGB", (W, H), WHITE)
    draw = ImageDraw.Draw(img)

    # Thin navy frame.
    draw.rectangle([10, 10, W - 11, H - 11], outline=NAVY, width=2)

    f_mast = font(FONT_BOLD, 52)
    f_date = font(FONT_BOLD, 32)
    f_stand = font(FONT_REG, 23)
    f_kicker = font(FONT_BOLD, 17)
    f_fact = font(FONT_REG, 20)
    f_foot = font(FONT_REG, 16)

    y = 34
    centered(draw, y, MASTHEAD, f_mast, NAVY)
    y += 66
    draw.rectangle([MARGIN, y, W - MARGIN, y + 4], fill=RED)
    y += 18
    centered(draw, y, DATE_LINE, f_date, NAVY)
    y += 44
    centered(draw, y, STANDFIRST, f_stand, GREY)
    y += 36
    draw.line([MARGIN, y, W - MARGIN, y], fill=LIGHT, width=2)
    y += 16

    for i, (kicker, headline, fact) in enumerate(STORIES):
        y = draw_story(draw, y, kicker, headline, fact,
                       f_kicker, None, f_fact, lead=(i == 0))
        y += 10
        if i < len(STORIES) - 1:
            draw.line([MARGIN, y, W - MARGIN, y], fill=LIGHT, width=1)
            y += 11

    # Footer, pinned just above the frame.
    foot_w = draw.textlength(FOOTER, font=f_foot)
    draw.text(((W - foot_w) / 2, H - 44), FOOTER, font=f_foot, fill=GREY)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
