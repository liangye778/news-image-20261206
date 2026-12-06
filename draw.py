#!/usr/bin/env python3
"""Draw the 6 December 2026 world-news image, 1024x1024, under 1 MiB.

Pillow + DejaVu / Liberation only, no network, deterministic output:
fixed colours, fonts and layout, PNG saved with no metadata.
Run: python3 draw.py  -> writes entry.png beside this file.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
NAVY = (15, 42, 68)
NAVY2 = (22, 58, 90)
RED = (180, 35, 24)
RED_DK = (140, 24, 16)
INK = (24, 28, 34)
MUTED = (88, 96, 108)
PAPER = (247, 245, 239)
CARD = (255, 255, 255)
LINE = (205, 210, 216)
GOLD = (198, 148, 32)
TEAL = (14, 116, 110)
SEA = (18, 64, 96)

def font(bold=False, size=14):
    paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    for p in paths:
        try:
            return ImageFont.truetype(p, size)
        except Exception:
            continue
    return ImageFont.load_default()

def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def para(draw, x, y, text, fnt, width, fill=INK, leading=None):
    lh = leading or int(fnt.size * 1.32)
    for ln in wrap(draw, text, fnt, width):
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y

def card(draw, x, y, w, h, tag, tag_fill, title, body, title_size=15, body_size=12):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=8, fill=CARD,
                           outline=LINE, width=1)
    tw = int(draw.textlength(tag, font=font(True, 10))) + 14
    draw.rounded_rectangle([x, y, x + tw, y + 20], radius=6, fill=tag_fill)
    draw.rectangle([x, y + 14, x + tw, y + 20], fill=tag_fill)
    draw.text((x + 7, y + 3), tag, font=font(True, 10), fill=(255, 255, 255))
    ty = para(draw, x + 10, y + 26, title, font(True, title_size), w - 20,
              leading=int(title_size * 1.18))
    para(draw, x + 10, ty + 2, body, font(False, body_size), w - 20,
         fill=MUTED, leading=int(body_size * 1.3))

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- masthead ---
    d.rectangle([0, 0, W, 84], fill=NAVY)
    d.rectangle([0, 84, W, 88], fill=GOLD)
    d.text((18, 12), "THE WORLD IN ONE DAY", font=font(True, 40), fill=(255, 255, 255))
    d.text((18, 58), "Sunday, 6 December 2026  —  world news in one picture",
           font=font(False, 16), fill=(205, 220, 235))
    d.rounded_rectangle([812, 12, 1006, 72], radius=8, outline=(255, 255, 255), width=2)
    d.text((828, 17), "6 DEC 2026", font=font(True, 22), fill=(255, 255, 255))
    d.text((828, 46), "30 STORIES  •  6 REGIONS", font=font(False, 12),
           fill=(205, 220, 235))

    # --- lead banner ---
    d.rectangle([0, 88, W, 252], fill=RED)
    d.text((18, 100), "LEAD  —  STRAIT OF HORMUZ", font=font(True, 15), fill=(255, 214, 200))
    para(d, 18, 124, "Five tankers hit by explosions and fire",
         font(True, 30), 660, fill=(255, 255, 255), leading=34)
    para(d, 18, 196, "Iran says five tankers caught fire after explosions in the strait. "
         "UK maritime authorities confirm at least two struck by projectiles "
         "off the UAE — one on fire, crews safe.",
         font(False, 14), 660, fill=(255, 228, 220), leading=19)
    # drawn strait scene, right side
    sx, sy = 706, 100
    d.rectangle([sx, sy, sx + 300, sy + 140], fill=SEA)
    d.rectangle([sx, sy + 96, sx + 300, sy + 140], fill=(10, 42, 66))
    for bx, bw in [(sx + 18, 120), (sx + 168, 105)]:
        d.rectangle([bx, sy + 78, bx + bw, sy + 98], fill=(30, 30, 34))
        d.rectangle([bx + 8, sy + 64, bx + 34, sy + 78], fill=(210, 210, 205))
        d.polygon([(bx + 30, sy + 64), (bx + 44, sy + 38), (bx + 58, sy + 64)],
                  fill=(245, 150, 30))
        d.polygon([(bx + 52, sy + 64), (bx + 62, sy + 46), (bx + 74, sy + 64)],
                  fill=(255, 210, 60))
        d.ellipse([bx + 36, sy + 22, bx + 62, sy + 44], fill=(120, 120, 118))
    d.text((sx + 6, sy + 104), "STRAIT CARRIES A FIFTH", font=font(True, 10), fill=(255, 255, 255))
    d.text((sx + 6, sy + 118), "OF THE WORLD'S OIL & GAS", font=font(True, 10), fill=(255, 255, 255))

    # --- medium cards: 2 rows x 3 ---
    mediums = [
        ("MARKETS", RED_DK, "Bitcoin falls below $42,000",
         "To about $41,700 late Friday, then near $44,600 — down ~16.5% in a day. "
         "Nvidia -7.8% to $138.81; Nasdaq -2.4%. A quantum-encryption warning rattled crypto."),
        ("FORT HOOD", NAVY2, "Hasan executed by firing squad",
         "Nidal Hasan, who killed 13 in the 2009 Fort Hood shooting, is put to death "
         "on 5 Dec, 1:17pm. First US military firing squad since WWII. Trump: an “act of justice”."),
        ("FUJIAN", TEAL, "26 killed in tunnel fire",
         "A truck catches fire at 11:50pm on 5 Dec in the Jikeng tunnel, trapping a "
         "bus of about 40 people. 10 injured. Deadliest road tunnel fire in years."),
        ("PAKISTAN", RED_DK, "Mine attack: 5 killed, hostages taken",
         "Militants hit Barrick's Reko Diq mine camp; about two dozen hostages taken, "
         "incl. Australians and South Africans. 950+ secured; 8 hostages later reported dead."),
        ("UKRAINE", NAVY2, "MI6: 600,000+ Russians killed",
         "Chief Blaise Metreweli: over 1.6m Russian casualties; Russia took just 0.3% "
         "of Ukraine in 2026. A huge overnight attack kills 4; a drone hits a Christmas tree crowd."),
        ("RIYADH", TEAL, "Houthi missile over Riyadh stopped",
         "The Saudi-led coalition intercepts a Houthi cruise missile over Riyadh and "
         "launches a “decisive response”. Houthis claim a hit on a Riyadh financial centre."),
    ]
    cw, ch, gap = 322, 132, 12
    for i, (tag, col, title, body) in enumerate(mediums):
        x = 14 + (i % 3) * (cw + gap)
        y = 264 + (i // 3) * (ch + 10)
        card(d, x, y, cw, ch, tag, col, title, body)

    # --- short grid header ---
    d.rectangle([0, 536, W, 562], fill=NAVY2)
    d.text((18, 541), "ALSO TODAY  —  23 MORE STORIES, PLACE BY PLACE",
           font=font(True, 14), fill=(255, 255, 255))
    d.text((700, 541), "EACH LINE: PLACE  •  WHAT HAPPENED",
           font=font(False, 12), fill=(205, 220, 235))

    shorts = [
        ("WASHINGTON", "Trump defends his foreign policy in a Reagan Library speech amid electoral setbacks."),
        ("WASHINGTON", "Trump names UN ambassador Mike Waltz as White House Press Secretary."),
        ("WASHINGTON", "Democrats seek leverage over the Iran war in shutdown talks before next week's deadline."),
        ("TEXAS", "A US immigration agent critically injures a man in a shooting in Texas."),
        ("GAZA", "Winter storm floods displacement camps; suspected meningitis cases quadruple, doctors warn."),
        ("ISRAEL", "Eisenkot welcomes six breakaway lawmakers and plans a government without Netanyahu."),
        ("DOHA", "Iran's Araghchi: US war goals failed, urges talks. Guterres: Hormuz could reopen."),
        ("BEIJING", "Reuters reports China tested a satellite-based missile interception."),
        ("TOKYO", "Japan eyes household support of up to $18.8bn a year."),
        ("NEW DELHI", "India and Canada review trade pact talks ahead of Modi's visit."),
        ("TOKYO", "Japan's court recognises overseas same-sex marriage (5 Dec)."),
        ("HONG KONG", "Joshua Wong appeals his 10-year sentence; Abby Choi murder verdicts (5 Dec)."),
        ("LONDON", "Corgis in Christmas jumpers stroll for the late Queen Elizabeth II; Senegal protests CAF awards."),
        ("PARIS", "Europe calls to strengthen cybersecurity against AI."),
        ("ABU DHABI", "Isack Hadjar takes his maiden F1 pole at the season-closing Abu Dhabi Grand Prix."),
        ("LONDON", "Chelsea beat Liverpool 3-0; Man Utd win 3-1 over Coventry after fans block the bus."),
        ("MILAN", "Inter salvage a 4-4 draw at Frosinone after trailing 4-1 at half-time."),
        ("GENEVA", "Chess Game 9 drawn (4 Dec): Sindarov still leads Gukesh 5-3, needs 2 points for the title."),
        ("SYDNEY", "Sydney Sixers win a third WBBL title by one wicket in a last-over finish."),
        ("WASHINGTON", "FBI warns AI is helping hackers automate cyberattacks on US targets."),
        ("NEW YORK", "UN in brief: Guterres condemns West Bank church attacks; first Ebola vaccine trial doses given."),
        ("OTTAWA", "Carney unveils a new climate plan and says Canada will miss its emissions targets (5 Dec)."),
        ("BRASILIA", "Brazil court allows Discord livestreams, suspended over a teen death."),
    ]
    sw, sh = 322, 39
    for i, (place, text) in enumerate(shorts):
        x = 14 + (i % 3) * (sw + gap)
        y = 570 + (i // 3) * sh
        d.text((x, y), place, font=font(True, 11), fill=RED_DK)
        para(d, x, y + 14, text, font(False, 11), sw, fill=INK, leading=13)
    # count box in the 24th cell
    x = 14 + 2 * (sw + gap)
    y = 570 + 7 * sh
    d.rounded_rectangle([x, y, x + sw, y + 38], radius=6, fill=NAVY)
    d.text((x + 10, y + 4), "30 STORIES  •  6 REGIONS", font=font(True, 12), fill=(255, 255, 255))
    d.text((x + 10, y + 21), "1 lead + 6 in depth + 23 in brief", font=font(False, 11),
           fill=(205, 220, 235))

    # --- timeline ---
    d.rectangle([0, 890, W, 938], fill=(232, 236, 240))
    d.text((18, 896), "TIMELINE", font=font(True, 12), fill=NAVY)
    tl = "2 DEC  quantum warning  •  3 DEC  Bitcoin below $53,000  •  4 DEC  F-16 down, pilot rescued"
    d.text((110, 896), tl, font=font(False, 12), fill=INK)
    d.text((18, 916), "5 DEC  MI6 toll, Hasan executed, tunnel fire  •  6 DEC  TODAY: tankers hit, Riyadh missile stopped",
           font=font(False, 12), fill=INK)

    # --- footer ---
    d.rectangle([0, 938, W, H], fill=NAVY)
    d.text((18, 948), "Sources: AP, AFP, Reuters, Xinhua / CCTV, Al Jazeera, CNN, CoinDesk, UKMTO, CENTCOM, MI6 via Doha Forum.",
           font=font(False, 12), fill=(205, 220, 235))
    d.text((18, 970), "F-16 friendly-fire account is Iran's claim only — the US says the cause is under investigation. "
           "Tanker count is Iran's claim; UKMTO confirms at least two.",
           font=font(False, 12), fill=(205, 220, 235))
    d.text((18, 994), "THE WORLD IN ONE DAY  •  SUNDAY, 6 DECEMBER 2026",
           font=font(True, 11), fill=(255, 255, 255))

    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png")

if __name__ == "__main__":
    main()
