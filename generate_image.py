# The World in One Day — Friday, 27 November 2026.
# A one-page newspaper front page, drawn entirely in code with Pillow.
# Deterministic: fixed fonts, fixed geometry, no timestamps, no random.
# Usage: python3 generate_image.py [output.png]

import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (26, 26, 26)
ACCENT = (164, 30, 34)
MUTED = (107, 101, 88)
GOLD = (176, 141, 46)
PANEL = (255, 255, 255)
LINE = (26, 26, 26)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


class FrontPage:
    def __init__(self):
        self.img = Image.new("RGB", (W, H), PAPER)
        self.d = ImageDraw.Draw(self.img)
        self.f_mast = font(SERIF_B, 58)
        self.f_dateline = font(SANS_B, 17)
        self.f_kicker = font(SANS_B, 14)
        self.f_lead_head = font(SERIF_B, 40)
        self.f_lead_body = font(SERIF, 19)
        self.f_head = font(SERIF_B, 23)
        self.f_body = font(SANS, 15)
        self.f_strip_head = font(SANS_B, 14)
        self.f_strip = font(SANS, 14)
        self.f_foot = font(SANS, 12)
        self.f_bignum = font(SERIF_B, 72)

    def rule(self, x0, y, x1, width=2, fill=INK):
        self.d.line([(x0, y), (x1, y)], fill=fill, width=width)

    def wrap(self, text, f, max_w):
        words = text.split()
        lines, cur = [], ""
        for w in words:
            trial = (cur + " " + w).strip()
            if self.d.textlength(trial, font=f) <= max_w:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
        return lines

    def para(self, x, y, text, f, max_w, fill=INK, leading=None):
        if leading is None:
            leading = f.size + 7
        for line in self.wrap(text, f, max_w):
            self.d.text((x, y), line, font=f, fill=fill)
            y += leading
        return y

    def kicker(self, x, y, text):
        self.d.text((x, y), text.upper(), font=self.f_kicker, fill=ACCENT)
        self.d.line([(x, y + 22), (x + 34, y + 22)], fill=ACCENT, width=3)
        return y + 30

    def masthead(self):
        d = self.d
        title = "THE WORLD IN ONE DAY"
        tw = d.textlength(title, font=self.f_mast)
        d.text(((W - tw) / 2, 26), title, font=self.f_mast, fill=INK)
        date = "FRIDAY  •  27 NOVEMBER 2026"
        dw = d.textlength(date, font=self.f_dateline)
        d.text(((W - dw) / 2, 96), date, font=self.f_dateline, fill=MUTED)
        self.rule(48, 126, W - 48, 3)
        self.rule(48, 132, W - 48, 1)

    def lead(self, x, y, w, h):
        d = self.d
        d.rectangle([x, y, x + w, y + h], fill=PANEL, outline=INK, width=2)
        yy = self.kicker(x + 24, y + 18, "Gulf crisis")
        # Big numeral on the right
        d.text((x + w - 150, y + 30), "2", font=self.f_bignum, fill=ACCENT)
        d.text((x + w - 152, y + 116), "KILLED", font=self.f_kicker, fill=INK)
        head = "Kuwait drone strike kills\ntwo Italians"
        hy = yy
        for line in head.split("\n"):
            d.text((x + 24, hy), line, font=self.f_lead_head, fill=INK)
            hy += 48
        body = ("Drones hit an air-defence station in Kuwait on "
                "Thursday, killing two Rheinmetall technicians. "
                "Kuwait and Italy blame Iran; Tehran denies any role.")
        self.para(x + 24, hy + 10, body, self.f_lead_body, w - 48)
        d.text((x + 24, y + h - 26), "Sources: Reuters, CNN, WSJ",
               font=self.f_foot, fill=MUTED)

    def panel(self, x, y, w, h, kicker, head, body):
        d = self.d
        d.rectangle([x, y, x + w, y + h], fill=PANEL, outline=INK, width=2)
        yy = self.kicker(x + 18, y + 14, kicker)
        hy = yy
        for line in self.wrap(head, self.f_head, w - 36):
            d.text((x + 18, hy), line, font=self.f_head, fill=INK)
            hy += 29
        self.para(x + 18, hy + 6, body, self.f_body, w - 36)

    def strip(self, x, y, w, h, items):
        d = self.d
        d.rectangle([x, y, x + w, y + h], fill=(238, 232, 214), outline=INK, width=2)
        d.text((x + 18, y + 10), "ALSO IN THE NEWS",
               font=self.f_strip_head, fill=ACCENT)
        yy = y + 34
        for item in items:
            d.text((x + 18, yy), "\u25aa", font=self.f_strip, fill=ACCENT)
            yy = self.para(x + 38, yy, item, self.f_strip, w - 56, leading=18)
            yy += 2

    def footer(self, y):
        d = self.d
        self.rule(48, y, W - 48, 1)
        note = ("All stories verified from reporting dated 27 November 2026  •  "
                "Sources: Reuters, AP, CNN, WSJ  •  The World in One Day")
        tw = d.textlength(note, font=self.f_foot)
        d.text(((W - tw) / 2, y + 10), note, font=self.f_foot, fill=MUTED)

    def build(self):
        self.masthead()
        self.lead(48, 150, 928, 240)
        gy, gh, gap = 404, 186, 14
        gw = (928 - gap) // 2
        self.panel(48, gy, gw, gh, "Trade",
                   "Partners reject US tariff case",
                   "China, Japan and the EU reject Washington's "
                   "new Section 301 duties on 14 economies. "
                   "China faces 20%, possibly 40%; the EU "
                   "insists on its 15% cap.")
        self.panel(48 + gw + gap, gy, gw, gh, "Diplomacy",
                   "Trump urges Putin to stop",
                   "The US president says he asked Russia's "
                   "leader to halt aggression across Europe, "
                   "as the war in Ukraine grinds on.")
        self.panel(48, gy + gh + gap, gw, gh, "Europe",
                   "De Cos to lead the ECB",
                   "European leaders pick Spain's Pablo "
                   "Hern\u00e1ndez de Cos to succeed Christine "
                   "Lagarde on 7 February — the first "
                   "Spaniard in the job.")
        self.panel(48 + gw + gap, gy + gh + gap, gw, gh, "Asia",
                   "China drills Taiwan landing",
                   "Beijing stages a weeks-long amphibious "
                   "drill off Fujian, linking civilian ships "
                   "into a floating bridge, satellite images "
                   "show.")
        self.strip(48, 804, 928, 160, [
            "Thanksgiving blizzard cuts power and delays flights across the US East Coast.",
            "Congo Ebola cases pass 12,000 as fighting disrupts aid; 5,904 dead.",
            "Markets steady after a bruising month; dollar set for a third monthly gain.",
            "South Korea repatriates six North Koreans rescued from a drifting boat.",
            "Australia sanctions two people over antisemitic attacks it blames on Iran.",
            "Guinea-Bissau delays elections by about two years after last year's coup.",
        ])
        self.footer(978)
        return self.img


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    page = FrontPage()
    img = page.build()
    img.save(out, "PNG")
    print(f"wrote {out} {os.path.getsize(out)} bytes")


if __name__ == "__main__":
    main()
